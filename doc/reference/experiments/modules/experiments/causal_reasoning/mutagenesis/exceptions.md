[Master Index](../../../../../README.md) / [Package Guide (`experiments`)](../../../../README.md)

# Module `experiments.causal_reasoning.mutagenesis.exceptions`

- **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/exceptions.py`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/exceptions.py) (30 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Declares the `MutagenesisDatasetUnavailableError` `DataclassException` raised when the remote CTU MariaDB server (`relational.fel.cvut.cz`) cannot be reached during dataset fetching, formatting the underlying SQLAlchemy error message and suggesting network verification or test skipping.

> **Module docstring:** Exceptions for the Mutagenesis causal-reasoning experiment.

## Contents

- **Classes:** [`MutagenesisDatasetUnavailableError`](#class-mutagenesisdatasetunavailableerror) (2 methods)

## Classes

### Class `MutagenesisDatasetUnavailableError`

**Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/exceptions.py:L13-L30`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/exceptions.py#L13-L30) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when the CTU relational-dataset repository cannot be reached.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reason` | `str` | *(required)* | The underlying database error's message. |

#### `MutagenesisDatasetUnavailableError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/exceptions.py:L23-L24`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/exceptions.py#L23-L24) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MutagenesisDatasetUnavailableError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/causal_reasoning/mutagenesis/exceptions.py:L26-L30`](../../../../../../../experiments/src/experiments/causal_reasoning/mutagenesis/exceptions.py#L26-L30) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
