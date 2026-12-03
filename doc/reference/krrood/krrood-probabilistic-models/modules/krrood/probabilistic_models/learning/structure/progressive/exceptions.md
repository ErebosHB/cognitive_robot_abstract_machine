[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.learning.structure.progressive.exceptions`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/exceptions.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/exceptions.py) (90 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 3 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Defines progressive probabilistic circuit exceptions (`ColumnStructureMismatchError`, `EarlierColumnShareOutOfRangeError`, `UnregisteredColumnError`) validating template alignment, lateral weight shares in `[0, 1)`, and column registration.

> **Module docstring:** Exceptions of progressive probabilistic circuits.

## Contents

- **Classes:** [`ColumnStructureMismatchError`](#class-columnstructuremismatcherror) (2 methods), [`EarlierColumnShareOutOfRangeError`](#class-earliercolumnshareoutofrangeerror) (2 methods), [`UnregisteredColumnError`](#class-unregisteredcolumnerror) (2 methods)

## Classes

### Class `ColumnStructureMismatchError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/exceptions.py:L23-L47`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/exceptions.py#L23-L47) | **Bases:** `ProbabilisticModelException`, `ValueError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 5 test

Exception raised when two columns of a progressive circuit differ in structure.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `left` | `Unit` | *(required)* | The unit of the first column where the columns differ. |
| `right` | `Unit` | *(required)* | The unit of the second column at the same position. |

#### `ColumnStructureMismatchError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/exceptions.py:L38-L44`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/exceptions.py#L38-L44) (7 LOC)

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

#### `ColumnStructureMismatchError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/exceptions.py:L46-L47`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/exceptions.py#L46-L47) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `EarlierColumnShareOutOfRangeError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/exceptions.py:L51-L69`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/exceptions.py#L51-L69) | **Bases:** `ProbabilisticModelException`, `ValueError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Exception raised when the start weight share of earlier columns is not in
`[0, 1)`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `earlier_column_share` | `float` | *(required)* | The share that is out of range. |

#### `EarlierColumnShareOutOfRangeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/exceptions.py:L62-L63`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/exceptions.py#L62-L63) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `EarlierColumnShareOutOfRangeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/exceptions.py:L65-L69`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/exceptions.py#L65-L69) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnregisteredColumnError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/exceptions.py:L73-L90`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/exceptions.py#L73-L90) | **Bases:** `ProbabilisticModelException`, `ValueError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 3 test

Exception raised when a column is used with a progressive circuit it does not belong
to.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `column` | `CircuitColumn` | *(required)* | The column that is not part of the progressive circuit. |

#### `UnregisteredColumnError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/exceptions.py:L84-L87`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/exceptions.py#L84-L87) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnregisteredColumnError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/exceptions.py:L89-L90`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/progressive/exceptions.py#L89-L90) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
