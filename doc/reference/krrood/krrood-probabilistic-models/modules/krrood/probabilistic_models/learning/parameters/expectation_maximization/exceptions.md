[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.learning.parameters.expectation_maximization.exceptions`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/exceptions.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/exceptions.py) (97 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 3 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Defines expectation-maximization exceptions (`StartingCircuitVariablesMismatchError`, `UnsupportedLayerError`, `UnsupportedLeafDistributionError`) raised when starting circuits have mismatched scopes or unsupported layer/leaf types.

> **Module docstring:** Exceptions of learning the parameters of a circuit by expectation maximization.

## Contents

- **Classes:** [`StartingCircuitVariablesMismatchError`](#class-startingcircuitvariablesmismatcherror) (2 methods), [`UnsupportedLayerError`](#class-unsupportedlayererror) (2 methods), [`UnsupportedLeafDistributionError`](#class-unsupportedleafdistributionerror) (2 methods)

## Classes

### Class `StartingCircuitVariablesMismatchError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/exceptions.py:L23-L51`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/exceptions.py#L23-L51) | **Bases:** `ProbabilisticModelException`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Exception raised when a fit is given other variables than those of the circuit it
starts from.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `circuit_variables` | `frozenset[Variable]` | *(required)* | The variables of the starting circuit. |
| `given_variables` | `frozenset[Variable]` | *(required)* | The variables the fit was given. |

#### `StartingCircuitVariablesMismatchError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/exceptions.py:L39-L45`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/exceptions.py#L39-L45) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `sorted`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `StartingCircuitVariablesMismatchError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/exceptions.py:L47-L51`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/exceptions.py#L47-L51) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedLayerError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/exceptions.py:L55-L76`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/exceptions.py#L55-L76) | **Bases:** `ProbabilisticModelException`, `TypeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

Exception raised when tensorized expectation maximization is asked to learn a
circuit with a layer whose parameters it cannot learn.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `layer_type` | `type` | *(required)* | The type of the layer that cannot be learned. |

#### `UnsupportedLayerError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/exceptions.py:L66-L70`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/exceptions.py#L66-L70) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedLayerError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/exceptions.py:L72-L76`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/exceptions.py#L72-L76) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedLeafDistributionError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/exceptions.py:L80-L97`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/exceptions.py#L80-L97) | **Bases:** `ProbabilisticModelException`, `TypeError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

Exception raised when a leaf distribution cannot be learned from weighted rows.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `distribution` | `ProbabilisticModel` | *(required)* | The distribution that cannot be learned. |

#### `UnsupportedLeafDistributionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/exceptions.py:L90-L94`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/exceptions.py#L90-L94) (5 LOC)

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

#### `UnsupportedLeafDistributionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/exceptions.py:L96-L97`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/exceptions.py#L96-L97) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
