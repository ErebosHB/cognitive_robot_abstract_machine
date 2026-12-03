[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../README.md)

# Module `krrood.probabilistic_models.adapters.exceptions`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/exceptions.py`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/exceptions.py) (60 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines the dataclass exceptions `CannotConvertError` and `NoConversionPathError` (subclasses of `ProbabilisticModelException`) raised when no `Converter` matches a data type or when `CircuitRepresentations.converters_between` finds no converter path to a requested representation.

> **Module docstring:** Exceptions raised when a circuit cannot be converted to another representation.

## Contents

- **Classes:** [`CannotConvertError`](#class-cannotconverterror) (2 methods), [`NoConversionPathError`](#class-noconversionpatherror) (2 methods)

## Classes

### Class `CannotConvertError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/exceptions.py:L13-L30`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/exceptions.py#L13-L30) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when no converter handles an object.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `data_type` | `type` | `field(kw_only=True)` | The type of the object that could not be converted. |

#### `CannotConvertError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/exceptions.py:L23-L24`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/exceptions.py#L23-L24) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `CannotConvertError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/exceptions.py:L26-L30`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/exceptions.py#L26-L30) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoConversionPathError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/exceptions.py:L34-L60`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/exceptions.py#L34-L60) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when no chain of converters leads from the representation of a circuit to the
requested representation.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `circuit_type` | `type` | `field(kw_only=True)` | The type of the circuit that was to be converted. |
| `representation` | `type` | `field(kw_only=True)` | The requested representation. |

#### `NoConversionPathError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/exceptions.py:L50-L54`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/exceptions.py#L50-L54) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoConversionPathError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/exceptions.py:L56-L60`](../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/exceptions.py#L56-L60) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
