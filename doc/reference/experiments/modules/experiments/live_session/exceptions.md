[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.live_session.exceptions`

- **Source:** [`experiments/src/experiments/live_session/exceptions.py`](../../../../../../experiments/src/experiments/live_session/exceptions.py) (60 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 2 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Declares `DataclassException` error types for `LiveSession` history and snapshot operations: `UnknownSnapshotError` (listing available snapshot names when an unknown snapshot is requested) and `NoPerformedCellError` (reporting the performed cell count when indexing out of bounds).

> **Module docstring:** What goes wrong when a live session is asked for a moment it does not have.

## Contents

- **Classes:** [`UnknownSnapshotError`](#class-unknownsnapshoterror) (2 methods), [`NoPerformedCellError`](#class-noperformedcellerror) (2 methods)

## Classes

### Class `UnknownSnapshotError`

**Source:** [`experiments/src/experiments/live_session/exceptions.py:L15-L34`](../../../../../../experiments/src/experiments/live_session/exceptions.py#L15-L34) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a session is asked to restore a snapshot under a name it has none under.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `snapshot_name` | `str` | *(required)* | The name asked for. |
| `known_names` | `list[str]` | *(required)* | The names the session has snapshots under. |

#### `UnknownSnapshotError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/live_session/exceptions.py:L30-L31`](../../../../../../experiments/src/experiments/live_session/exceptions.py#L30-L31) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnknownSnapshotError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/live_session/exceptions.py:L33-L34`](../../../../../../experiments/src/experiments/live_session/exceptions.py#L33-L34) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoPerformedCellError`

**Source:** [`experiments/src/experiments/live_session/exceptions.py:L38-L60`](../../../../../../experiments/src/experiments/live_session/exceptions.py#L38-L60) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a session is asked to go back to a cell it has not performed.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cell_index` | `int` | *(required)* | The position in the session's history asked for. |
| `performed_cells` | `int` | *(required)* | How many cells the session has performed. |

#### `NoPerformedCellError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/live_session/exceptions.py:L53-L57`](../../../../../../experiments/src/experiments/live_session/exceptions.py#L53-L57) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoPerformedCellError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/live_session/exceptions.py:L59-L60`](../../../../../../experiments/src/experiments/live_session/exceptions.py#L59-L60) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
