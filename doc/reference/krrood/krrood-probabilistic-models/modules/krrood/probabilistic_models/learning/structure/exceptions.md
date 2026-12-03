[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.learning.structure.exceptions`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py) (123 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 4 classes, 0 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Defines four structure-learning exceptions (`NoRowsToFitError`, `UnsupportedStructureVariableError`, `UnsupportedMutualInformationVariableError`, `LatentStatesMismatchError`) inheriting `ProbabilisticModelException`.

> **Module docstring:** Exceptions of learning the structure of a circuit from data.

## Contents

- **Classes:** [`NoRowsToFitError`](#class-norowstofiterror) (2 methods), [`UnsupportedStructureVariableError`](#class-unsupportedstructurevariableerror) (2 methods), [`UnsupportedMutualInformationVariableError`](#class-unsupportedmutualinformationvariableerror) (2 methods), [`LatentStatesMismatchError`](#class-latentstatesmismatcherror) (2 methods)

## Classes

### Class `NoRowsToFitError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py:L26-L35`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py#L26-L35) | **Bases:** `ProbabilisticModelException`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Exception raised when a circuit is to be fitted on a dataframe without rows.

#### `NoRowsToFitError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py:L31-L32`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py#L31-L32) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoRowsToFitError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py:L34-L35`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py#L34-L35) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedStructureVariableError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py:L39-L57`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py#L39-L57) | **Bases:** `ProbabilisticModelException`, `TypeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 4 test

Exception raised when a structure learner meets a variable it has no input
distribution for.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `Variable` | *(required)* | The variable. |

#### `UnsupportedStructureVariableError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py:L50-L54`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py#L50-L54) (5 LOC)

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

#### `UnsupportedStructureVariableError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py:L56-L57`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py#L56-L57) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedMutualInformationVariableError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py:L61-L87`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py#L61-L87) | **Bases:** `ProbabilisticModelException`, `TypeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Exception raised when an estimator of the mutual information meets a variable it
cannot estimate for.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `Variable` | *(required)* | The variable. |
| `estimator` | `MutualInformationEstimator` | *(required)* | The estimator. |

#### `UnsupportedMutualInformationVariableError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py:L77-L81`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py#L77-L81) (5 LOC)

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

#### `UnsupportedMutualInformationVariableError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py:L83-L87`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py#L83-L87) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `LatentStatesMismatchError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py:L91-L123`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py#L91-L123) | **Bases:** `ProbabilisticModelException`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Exception raised when the latent states to count initial parameters from do not hold
one state below the number of hidden states per row and variable.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shape` | `tuple[int, ...]` | *(required)* | The shape of the latent states. |
| `expected_shape` | `tuple[int, int]` | *(required)* | The number of rows and variables. |
| `hidden_states` | `int` | *(required)* | The number of states of every latent variable. |

#### `LatentStatesMismatchError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py:L112-L117`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py#L112-L117) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `LatentStatesMismatchError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py:L119-L123`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/exceptions.py#L119-L123) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
