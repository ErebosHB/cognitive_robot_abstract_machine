[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.orm.exceptions`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/exceptions.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/exceptions.py) (16 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines `DatabaseNotAvailableError`, raised when ORM database connections or required environment URIs are unavailable.

## Contents

- **Classes:** [`DatabaseNotAvailableError`](#class-databasenotavailableerror) (2 methods)

## Classes

### Class `DatabaseNotAvailableError`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/exceptions.py:L7-L16`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/exceptions.py#L7-L16) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Exception raised when a database is not available.

#### `DatabaseNotAvailableError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/exceptions.py:L12-L13`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/exceptions.py#L12-L13) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `DatabaseNotAvailableError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`semantic_digital_twin/src/semantic_digital_twin/orm/exceptions.py:L15-L16`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/orm/exceptions.py#L15-L16) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
