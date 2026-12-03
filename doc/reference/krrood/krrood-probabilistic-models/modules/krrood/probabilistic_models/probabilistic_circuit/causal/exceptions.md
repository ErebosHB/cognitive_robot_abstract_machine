[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.causal.exceptions`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py) (266 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 8 classes, 0 top-level functions, 14 total functions/methods (14 active, 0 test-only, 0 unreferenced)

## Overview

Defines the typed `ProbabilisticModelException` hierarchy for causal circuit verification and interventional queries. Provides `SupportDeterminismViolation` and its three concrete check failures (`MissingQueryVariableViolation`, `UnnormalizedMixtureViolation`, `OverlappingComponentsViolation`), the aggregate raiseable diagnostic result `SupportDeterminismVerificationResult`, and query-time errors `UnregisteredVariableError`, `EmptyInterventionalCircuitError`, and `NoCauseVariablesError`.

> **Module docstring:** Violations and exceptions of the checks a causal circuit makes.

## Contents

- **Classes:** [`SupportDeterminismViolation`](#class-supportdeterminismviolation) (0 methods), [`MissingQueryVariableViolation`](#class-missingqueryvariableviolation) (2 methods), [`UnnormalizedMixtureViolation`](#class-unnormalizedmixtureviolation) (2 methods), [`OverlappingComponentsViolation`](#class-overlappingcomponentsviolation) (2 methods), [`SupportDeterminismVerificationResult`](#class-supportdeterminismverificationresult) (2 methods), [`UnregisteredVariableError`](#class-unregisteredvariableerror) (2 methods), [`EmptyInterventionalCircuitError`](#class-emptyinterventionalcircuiterror) (2 methods), [`NoCauseVariablesError`](#class-nocausevariableserror) (2 methods)

## Classes

### Class `SupportDeterminismViolation`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py:L20-L27`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py#L20-L27) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass` | **Class references:** 6 prod, 2 test

Base class for all violations produced by verify_support_determinism().

Each violation is also a raiseable
`krrood.probabilistic_models.exceptions.ProbabilisticModelException`.
Subclasses implement error_message().

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MissingQueryVariableViolation`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py:L31-L55`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py#L31-L55) | **Bases:** `SupportDeterminismViolation` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

Violation raised when a Variable declared in a query_set is absent from the circuit.

Produced by Check 1 of verify_support_determinism().

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `missing_variables` | `list[Variable]` | *(required)* | Variables present in the query_set but not in the circuit. |
| `available_variables` | `list[Variable]` | *(required)* | All Variables currently registered in the circuit. |

#### `MissingQueryVariableViolation.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py:L46-L52`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py#L46-L52) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingQueryVariableViolation.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py:L54-L55`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py#L54-L55) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnnormalizedMixtureViolation`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py:L59-L87`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py#L59-L87) | **Bases:** `SupportDeterminismViolation`, `Generic[NodeType]`, `SubClassSafeGeneric` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 0 test

Violation raised when the log-weights of a mixture do not sum to log(1).

Produced by Check 2 of verify_support_determinism(). Unnormalized mixtures produce
incorrect backdoor adjustment probabilities.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mixture` | `NodeType` | *(required)* | The offending mixture, as the representation it was read from refers to its nodes. |
| `actual_log_weight_sum` | `float` | *(required)* | The actual sum of log-weights, which should be 0.0. |

#### `UnnormalizedMixtureViolation.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py:L79-L84`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py#L79-L84) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnnormalizedMixtureViolation.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py:L86-L87`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py#L86-L87) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `OverlappingComponentsViolation`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py:L91-L120`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py#L91-L120) | **Bases:** `SupportDeterminismViolation`, `Generic[NodeType]`, `SubClassSafeGeneric` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 4 test

Violation raised when the components of a mixture have overlapping support on a
declared query Variable.

Produced by Check 3 of verify_support_determinism(). Overlapping supports violate
the support-determinism property required for tractable backdoor adjustment.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `mixture` | `NodeType` | *(required)* | The offending mixture, as the representation it was read from refers to its nodes. |
| `query_variable` | `Variable` | *(required)* | The declared query Variable on which the overlap was detected. |

#### `OverlappingComponentsViolation.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py:L112-L117`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py#L112-L117) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `OverlappingComponentsViolation.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py:L119-L120`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py#L119-L120) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `SupportDeterminismVerificationResult`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py:L124-L177`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py#L124-L177) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass` | **Class references:** 4 prod, 10 test

Result of verifying support determinism of a circuit against its Marginal
Determinism Variable Tree.

Support determinism requires that for each declared cause Variable,
SumUnit children have disjoint support regions — i.e. each child
exclusively owns a non-overlapping partition of that Variable's domain.
This structural property is required for tractable backdoor adjustment.

Based on the Q-determinism condition from:
    Broadrick et al. (2023), Tractable Probabilistic Circuits
    https://arxiv.org/abs/2304.07438

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `passed` | `bool` | *(required)* | True if all three checks passed with no violations. |
| `violations` | `list[SupportDeterminismViolation]` | *(required)* | Typed violations found, in check order.  Empty when passed is True. |
| `checked_query_sets` | `list[set[Variable]]` | *(required)* | All non-empty query_sets from the Marginal Determinism Variable Tree. |
| `circuit_variables` | `list[Variable]` | *(required)* | All Variables present in the circuit at verification time. |

#### `SupportDeterminismVerificationResult.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py:L161-L174`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py#L161-L174) (14 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `'\n'.join`, `lines.append`, `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `SupportDeterminismVerificationResult.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py:L176-L177`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py#L176-L177) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnregisteredVariableError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py:L181-L209`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py#L181-L209) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 2 test

Raised when a Variable passed to backdoor_adjustment or diagnose_failure is not
registered as a cause or effect Variable in the CausalCircuit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable_name` | `str` | *(required)* | Name of the unregistered Variable. |
| `registered_names` | `list[str]` | *(required)* | Names of all Variables registered in the relevant role. |
| `role` | `str` | *(required)* | Either 'cause' or 'effect', describing which role the Variable was expected in. |

#### `UnregisteredVariableError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py:L202-L206`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py#L202-L206) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnregisteredVariableError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py:L208-L209`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py#L208-L209) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `EmptyInterventionalCircuitError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py:L213-L244`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py#L213-L244) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Raised when backdoor_adjustment produces no ProductUnit components, meaning the
interventional circuit is empty.

This indicates the cause Variable's observed value lies entirely outside the
training distribution, or the adjustment variables produce no valid strata.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cause_variable_name` | `str` | *(required)* | Name of the cause Variable for which the circuit is empty. |
| `adjustment_variable_names` | `list[str]` | *(required)* | Names of adjustment Variables used, empty list if no adjustment was applied. |

#### `EmptyInterventionalCircuitError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py:L232-L241`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py#L232-L241) (10 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `EmptyInterventionalCircuitError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py:L243-L244`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py#L243-L244) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoCauseVariablesError`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py:L248-L266`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py#L248-L266) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when diagnose_failure finds no numeric cause Variables in observed_values
that match any registered cause Variable.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `registered_cause_names` | `list[str]` | *(required)* | Names of all cause Variables registered in the CausalCircuit. |

#### `NoCauseVariablesError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py:L259-L263`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py#L259-L263) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoCauseVariablesError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py:L265-L266`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/causal/exceptions.py#L265-L266) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
