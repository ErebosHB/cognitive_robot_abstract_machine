[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../README.md)

# Module `krrood.probabilistic_models.exceptions`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py) (384 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 17 classes, 0 top-level functions, 32 total functions/methods (32 active, 0 test-only, 0 unreferenced)

## Overview

Defines the root `ProbabilisticModelException` (inheriting `DataclassException`) and 16 concrete domain exceptions covering query tractability and validity (`UnboundedEventError`, `IntractableError`, `UndefinedOperationError`, `ProbabilisticCircuitRequiredError`, `EventIsNotABoxError`, `NoClosedFormError`, `InvalidMomentOrderError`, `EventMixesPointsAndIntervalsError`), distribution parameterization (`ShapeMismatchError`, `VariableNotInDistributionError`, `NonContinuousVariableError`, `SuccessProbabilityOutsideUnitIntervalError`), and composition checks (`MixtureOverDifferentVariablesError`, `ProductOverSharedVariablesError`, `EmptyCompositionError`, `NumberOfWeightsMismatchError`).

> **Module docstring:** The exceptions raised by probabilistic models and their queries.

## Contents

- **Classes:** [`ProbabilisticModelException`](#class-probabilisticmodelexception) (0 methods), [`UnboundedEventError`](#class-unboundedeventerror) (2 methods), [`IntractableError`](#class-intractableerror) (2 methods), [`UndefinedOperationError`](#class-undefinedoperationerror) (2 methods), [`ProbabilisticCircuitRequiredError`](#class-probabilisticcircuitrequirederror) (2 methods), [`EventIsNotABoxError`](#class-eventisnotaboxerror) (2 methods), [`ShapeMismatchError`](#class-shapemismatcherror) (2 methods), [`VariableNotInDistributionError`](#class-variablenotindistributionerror) (2 methods), [`NonContinuousVariableError`](#class-noncontinuousvariableerror) (2 methods), [`NoClosedFormError`](#class-noclosedformerror) (2 methods), [`InvalidMomentOrderError`](#class-invalidmomentordererror) (2 methods), [`EventMixesPointsAndIntervalsError`](#class-eventmixespointsandintervalserror) (2 methods), [`MixtureOverDifferentVariablesError`](#class-mixtureoverdifferentvariableserror) (2 methods), [`ProductOverSharedVariablesError`](#class-productoversharedvariableserror) (2 methods), [`EmptyCompositionError`](#class-emptycompositionerror) (2 methods), [`NumberOfWeightsMismatchError`](#class-numberofweightsmismatcherror) (2 methods), [`SuccessProbabilityOutsideUnitIntervalError`](#class-successprobabilityoutsideunitintervalerror) (2 methods)

## Classes

### Class `ProbabilisticModelException`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L20-L23`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L20-L23) | **Bases:** `DataclassException`, `ABC` | **Decorators:** `@dataclass` | **Class references:** 50 prod, 6 test

Raised when a probabilistic model, or a query of one, is in an illegal state.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `UnboundedEventError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L27-L45`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L27-L45) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass` | **Class references:** 6 prod, 4 test

Raised when a uniform measure is asked for over an event that does not bound one of
its continuous variables from below and above.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `Variable` | *(required)* | The variable without bounds. |

#### `UnboundedEventError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L38-L42`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L38-L42) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnboundedEventError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L44-L45`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L44-L45) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `IntractableError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L49-L62`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L49-L62) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass` | **Class references:** 7 prod, 2 test

Exception raised when an inference is intractable for a model.

For instance, the mode of a non-deterministic model.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `model` | `ProbabilisticModel` | *(required)* |  |

#### `IntractableError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L58-L59`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L58-L59) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `IntractableError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L61-L62`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L61-L62) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UndefinedOperationError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L66-L79`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L66-L79) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass` | **Class references:** 11 prod, 3 test

Exception raised when an operation is not defined for a model.

For instance, invoking the CDF of a model that contains symbolic variables.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `model` | `ProbabilisticModel` | *(required)* |  |

#### `UndefinedOperationError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L75-L76`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L75-L76) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UndefinedOperationError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L78-L79`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L78-L79) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ProbabilisticCircuitRequiredError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L83-L101`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L83-L101) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 3 test

Exception raised when a distribution is asked for something whose answer only a
probabilistic circuit can represent.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `model` | `ProbabilisticModel` | *(required)* | The distribution that was asked. |

#### `ProbabilisticCircuitRequiredError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L94-L98`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L94-L98) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`
- Overridden by: `krrood.probabilistic_models.exceptions.EventIsNotABoxError.error_message`

#### `ProbabilisticCircuitRequiredError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L100-L101`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L100-L101) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Overridden by: `krrood.probabilistic_models.exceptions.EventIsNotABoxError.suggest_correction`

### Class `EventIsNotABoxError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L105-L126`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L105-L126) | **Bases:** `ProbabilisticCircuitRequiredError` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 2 test

Exception raised when a model is asked to confine itself to something other than a
single box.

A box is one simple interval per variable. Anything wider leaves a shape no single
truncated distribution describes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `event` | `Event` | *(required)* | What it was asked to confine itself to. |

#### `EventIsNotABoxError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L119-L120`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L119-L120) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.exceptions.ProbabilisticCircuitRequiredError.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `EventIsNotABoxError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L122-L126`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L122-L126) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.exceptions.ProbabilisticCircuitRequiredError.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ShapeMismatchError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L130-L149`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L130-L149) | **Bases:** `ProbabilisticModelException`, `ValueError` | **Decorators:** `@dataclass` | **Class references:** 36 prod, 17 test

Exception raised when the shape of two objects does not match.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `received_shape` | `Any` | *(required)* | The first object to compare. |
| `expected_shape` | `Any` | *(required)* | The second object to compare. |

#### `ShapeMismatchError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L145-L146`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L145-L146) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ShapeMismatchError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L148-L149`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L148-L149) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `VariableNotInDistributionError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L153-L178`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L153-L178) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 4 test

Exception raised when a variable is named that a distribution is not over.

A distribution's mean and covariance are laid out by its own variables, so a
variable outside them has no index to be read from or written to.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `Variable` | *(required)* | The variable that was named. |
| `variables` | `list[Variable]` | *(required)* | The variables the distribution is over. |

#### `VariableNotInDistributionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L171-L175`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L171-L175) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `VariableNotInDistributionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L177-L178`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L177-L178) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NonContinuousVariableError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L182-L199`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L182-L199) | **Bases:** `ProbabilisticModelException`, `ValueError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Exception raised when a model that only fits continuous variables is given others.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `list[Variable]` | *(required)* | The variables that are not continuous. |

#### `NonContinuousVariableError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L192-L196`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L192-L196) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NonContinuousVariableError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L198-L199`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L198-L199) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoClosedFormError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L203-L223`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L203-L223) | **Bases:** `ProbabilisticModelException`, `NotImplementedError` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 4 test

Exception raised when a query has no answer that the model or layer that was asked
can represent in closed form.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `asked_type` | `type` | *(required)* | The type of the model or layer that was asked. |
| `query` | `Callable` | *(required)* | The method that was queried. |

#### `NoClosedFormError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L219-L220`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L219-L220) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoClosedFormError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L222-L223`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L222-L223) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidMomentOrderError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L227-L242`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L227-L242) | **Bases:** `ProbabilisticModelException`, `ValueError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Exception raised when a moment is asked for an order that is not a whole number or
is negative.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `order` | `Any` | *(required)* | The order that was asked for. |

#### `InvalidMomentOrderError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L238-L239`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L238-L239) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidMomentOrderError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L241-L242`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L241-L242) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `EventMixesPointsAndIntervalsError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L246-L266`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L246-L266) | **Bases:** `ProbabilisticModelException`, `ValueError` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 4 test

Exception raised when an event is to be measured uniformly while one of its
continuous variables takes points and intervals at once.

A point has no width, so there is no weight that puts it in proportion to an
interval.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `event` | `SimpleEvent` | *(required)* | The event whose variable mixes them. |

#### `EventMixesPointsAndIntervalsError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L260-L263`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L260-L263) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `EventMixesPointsAndIntervalsError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L265-L266`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L265-L266) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MixtureOverDifferentVariablesError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L270-L291`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L270-L291) | **Bases:** `ProbabilisticModelException`, `ValueError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Exception raised when a mixture is built of components that are not over the same
variables.

A mixture is only smooth if every component models the same variables, so a query
over a mixture of differing components has no well-defined answer.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables_per_component` | `list[list[Variable]]` | *(required)* | The variables of every component, in the order the components were given. |

#### `MixtureOverDifferentVariablesError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L284-L288`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L284-L288) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MixtureOverDifferentVariablesError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L290-L291`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L290-L291) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ProductOverSharedVariablesError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L295-L316`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L295-L316) | **Bases:** `ProbabilisticModelException`, `ValueError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Exception raised when a product is built of factors that share a variable.

A product is only decomposable if its factors are over disjoint variables, so a
shared variable would be counted twice.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shared_variables` | `list[Variable]` | *(required)* | The variables that more than one factor is over. |

#### `ProductOverSharedVariablesError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L308-L313`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L308-L313) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ProductOverSharedVariablesError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L315-L316`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L315-L316) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `EmptyCompositionError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L320-L334`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L320-L334) | **Bases:** `ProbabilisticModelException`, `ValueError` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 3 test

Exception raised when a mixture or a product is built of no components at all.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `composition` | `Callable` | *(required)* | The method that was called. |

#### `EmptyCompositionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L330-L331`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L330-L331) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `EmptyCompositionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L333-L334`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L333-L334) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NumberOfWeightsMismatchError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L338-L360`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L338-L360) | **Bases:** `ProbabilisticModelException`, `ValueError` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 4 test

Exception raised when a mixture does not get exactly one weight per component.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_weights` | `int` | *(required)* | The number of weights given. |
| `number_of_components` | `int` | *(required)* | The number of components to mix. |

#### `NumberOfWeightsMismatchError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L353-L357`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L353-L357) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NumberOfWeightsMismatchError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L359-L360`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L359-L360) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `SuccessProbabilityOutsideUnitIntervalError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L364-L384`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L364-L384) | **Bases:** `ProbabilisticModelException`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 4 test

Exception raised when a binomial distribution is given a success probability that is
not a probability.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `success_probabilities` | `list[float]` | *(required)* | The success probabilities outside of [0, 1]. |

#### `SuccessProbabilityOutsideUnitIntervalError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L377-L381`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L377-L381) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `SuccessProbabilityOutsideUnitIntervalError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py:L383-L384`](../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/exceptions.py#L383-L384) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
