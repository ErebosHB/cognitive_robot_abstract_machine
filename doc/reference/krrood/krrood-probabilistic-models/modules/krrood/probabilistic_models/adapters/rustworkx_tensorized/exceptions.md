[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.adapters.rustworkx_tensorized.exceptions`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/exceptions.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/exceptions.py) (53 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines `NotExactlyOneRootError` and `UnitNotConvertedError` for validation failures when converting rustworkx `ProbabilisticCircuit` instances to `LayeredProbabilisticCircuit` instances or looking up a converted unit's `LayerNode`.

> **Module docstring:** Exceptions raised when converting between rustworkx and tensorized circuits.

## Contents

- **Classes:** [`NotExactlyOneRootError`](#class-notexactlyonerooterror) (2 methods), [`UnitNotConvertedError`](#class-unitnotconvertederror) (2 methods)

## Classes

### Class `NotExactlyOneRootError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/exceptions.py:L19-L34`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/exceptions.py#L19-L34) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when the converted layers of a circuit do not contain exactly one layer that
holds the root of the circuit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_roots` | `int` | `field(kw_only=True)` | The number of converted layers whose first unit is the root. |

#### `NotExactlyOneRootError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/exceptions.py:L30-L31`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/exceptions.py#L30-L31) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NotExactlyOneRootError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/exceptions.py:L33-L34`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/exceptions.py#L33-L34) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnitNotConvertedError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/exceptions.py:L38-L53`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/exceptions.py#L38-L53) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when a unit is looked up that no layer of a converted circuit was created
from.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `unit` | `Unit` | *(required)* | The unit. |

#### `UnitNotConvertedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/exceptions.py:L49-L50`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/exceptions.py#L49-L50) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnitNotConvertedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/exceptions.py:L52-L53`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/exceptions.py#L52-L53) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
