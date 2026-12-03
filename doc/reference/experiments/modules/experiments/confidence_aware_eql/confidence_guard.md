[Master Index](../../../../README.md) / [Package Guide (`experiments`)](../../../README.md)

# Module `experiments.confidence_aware_eql.confidence_guard`

- **Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_guard.py`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_guard.py) (119 lines)
- **Package / Subpackage:** `experiments`
- **Definitions:** 2 classes, 1 top-level functions, 4 total functions/methods (3 active, 1 test-only, 0 unreferenced)

## Overview

Integrates out-of-distribution (OOD) detection directly into EQL rule evaluation via `ConfidenceGuardObserver` (an `EvaluationObserver` subclass implementing `on_conclusions_processed`), `UnfamiliarInstanceError`, and `evaluate_with_confidence_guard`. Whenever a rule conclusion binds a domain instance whose log-likelihood falls below its class-specific threshold in `ConfidenceModel`, evaluation is immediately aborted to prevent committing conclusions on unfamiliar objects.

> **Module docstring:** Block a rule's conclusions from committing to an out-of-distribution object.

This wires the confidence model into EQL's evaluation pipeline through the
`on_conclusions_processed` hook of
`krrood.entity_query_language.evaluation_context.EvaluationObserver`: whenever a
rule's conclusions are processed, the object each conclusion just bound is checked
against a fitted `experiments.confidence_aware_eql.confidence_model.ConfidenceModel`,
and evaluation is aborted if the object is unfamiliar.

## Contents

- **Top-Level Functions:** [`evaluate_with_confidence_guard`](#evaluate_with_confidence_guard)
- **Classes:** [`UnfamiliarInstanceError`](#class-unfamiliarinstanceerror) (2 methods), [`ConfidenceGuardObserver`](#class-confidenceguardobserver) (1 methods)

## Top-Level Functions

### `evaluate_with_confidence_guard`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_guard.py:L90-L119`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_guard.py#L90-L119) (30 LOC)

```python
def evaluate_with_confidence_guard(expression: SymbolicExpression, confidence_model: ConfidenceModel) -> Iterator[Any]
```

**Explanation:** Evaluates a KRROOD EQL `SymbolicExpression` with a `ConfidenceGuardObserver` wired into its active `EvaluationContext`. Builds the default evaluation context up front via `create_default_evaluation_context()`, appends `ConfidenceGuardObserver(confidence_model)`, registers `expression._conditions_root_` via `set_active_root_if_not_set`, installs the context, yields all results from `expression.evaluate()`, and restores the previous context in a `finally` block. Aborts with `UnfamiliarInstanceError` if any rule conclusion binds an OOD instance; exercised by the confidence-aware EQL test suite.

**Contract (Docstring):** Evaluate a rule expression with a `ConfidenceGuardObserver` attached.

Builds the default evaluation context up front (rather than letting `expression`
create its own while evaluating) so the extra observer can be appended, and so the
conditions root can be claimed before evaluation starts; both steps normally happen
inside `krrood.entity_query_language.core.base_expressions.SymbolicExpression._evaluate_`
itself, which only runs them when it creates its own context.

**Parameters:**
- `expression`: `SymbolicExpression` — The rule expression to evaluate under the guard.
- `confidence_model`: `ConfidenceModel` — The confidence model every concluded object is checked against.

**Returns:** `Iterator[Any]` — An iterator over the expression's results.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `expression.evaluate`, `set_evaluation_context`, `context.active_conditions_root.set_active_root_if_not_set`, `context.observers.append`, `ConfidenceGuardObserver`, `create_default_evaluation_context`, `get_evaluation_context`
- Raises: `UnfamiliarInstanceError` (If any processed conclusion binds an instance the confidence model judges unfamiliar.)

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/experiments_test/confidence_aware_eql/test_confidence_guard.py:62 (test_familiar_object_lets_the_rule_proceed)`, `test/experiments_test/confidence_aware_eql/test_confidence_guard.py:75 (test_unfamiliar_instance_raises_unfamiliar_instance_error)`

## Classes

### Class `UnfamiliarInstanceError`

**Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_guard.py:L33-L56`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_guard.py#L33-L56) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 2 test

Raised when a rule concludes on an instance the confidence model judges unfamiliar.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `instance` | `Any` | *(required)* | The instance a rule's conclusion bound that was judged unfamiliar. |
| `log_likelihood` | `float` | *(required)* | The instance's log-likelihood under the confidence model. |
| `threshold` | `float` | *(required)* | The familiarity threshold the log-likelihood fell below. |

#### `UnfamiliarInstanceError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_guard.py:L49-L53`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_guard.py#L49-L53) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnfamiliarInstanceError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_guard.py:L55-L56`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_guard.py#L55-L56) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ConfidenceGuardObserver`

**Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_guard.py:L60-L87`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_guard.py#L60-L87) | **Bases:** `EvaluationObserver` | **Decorators:** `@dataclass` | **Class references:** 1 prod, 0 test

Raises `UnfamiliarInstanceError` for any conclusion bound to an unfamiliar
instance.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `confidence_model` | `ConfidenceModel` | *(required)* | The fitted confidence model every concluded instance is checked against. |

#### `ConfidenceGuardObserver.on_conclusions_processed`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`experiments/src/experiments/confidence_aware_eql/confidence_guard.py:L69-L87`](../../../../../../experiments/src/experiments/confidence_aware_eql/confidence_guard.py#L69-L87) (19 LOC)

```python
def on_conclusions_processed(self, *, expression: SymbolicExpression, result: OperationResult) -> None
```

**Explanation:** Check every instance this rule just concluded and raise on the first unfamiliar
one.

**Parameters:**
- `expression`: `SymbolicExpression` — The rule whose conclusions were processed.
- `result`: `OperationResult` — The result carrying the bindings the conclusions just updated.

**Returns:** `None`

**Implementation Details:**
- Key calls: `result.bindings.get`, `self.confidence_model.log_likelihood_of`, `self.confidence_model.threshold_for`, `UnfamiliarInstanceError`
- Raises: `UnfamiliarInstanceError` (If a conclusion's bound instance is unfamiliar.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.entity_query_language.evaluation_context.EvaluationObserver.on_conclusions_processed) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.entity_query_language.evaluation_context.EvaluationObserver.on_conclusions_processed`
