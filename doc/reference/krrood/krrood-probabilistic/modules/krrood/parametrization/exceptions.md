[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic`)](../../../README.md)

# Module `krrood.parametrization.exceptions`

- **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py) (429 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic`
- **Definitions:** 15 classes, 0 top-level functions, 30 total functions/methods (30 active, 0 test-only, 0 unreferenced)

## Overview

Centralizes 15 `DataclassException` subclasses (`InputError` and `ProbabilisticModelException` derivatives) covering random-event translation failures (`WhereExpressionIsFirstOrder`, `WhereExpressionHasNoRandomEventRepresentation`), parametrization errors (`EmptyVariableDomain`, `InvalidEllipsis`, `AssignedValueHasNoRandomEventRepresentation`, `AttributeNotParameterized`, `AmbiguousVariableName`), sample/domain encoding limits (`ModelVariableNotBound`, `ValueOutsideVariableDomain`, `DomainElementsIndistinguishableInSamples`), registry constraints (`UnboundedParameterError`, `JointQueryAcrossClassesNotSupported`, `RelationalCircuitRegistryRequiresMatch`), and causal query preconditions (`DoRequiresCausalCircuitModel`, `MultipleEffectVariablesNotSupported`).

> **Module docstring:** Exceptions raised while parametrizing entity queries and answering probabilistic queries
over them.

## Contents

- **Classes:** [`WhereExpressionIsFirstOrder`](#class-whereexpressionisfirstorder) (2 methods), [`WhereExpressionHasNoRandomEventRepresentation`](#class-whereexpressionhasnorandomeventrepresentation) (2 methods), [`EmptyVariableDomain`](#class-emptyvariabledomain) (2 methods), [`InvalidEllipsis`](#class-invalidellipsis) (2 methods), [`ModelVariableNotBound`](#class-modelvariablenotbound) (2 methods), [`ValueOutsideVariableDomain`](#class-valueoutsidevariabledomain) (2 methods), [`DoRequiresCausalCircuitModel`](#class-dorequirescausalcircuitmodel) (2 methods), [`MultipleEffectVariablesNotSupported`](#class-multipleeffectvariablesnotsupported) (2 methods), [`JointQueryAcrossClassesNotSupported`](#class-jointqueryacrossclassesnotsupported) (2 methods), [`RelationalCircuitRegistryRequiresMatch`](#class-relationalcircuitregistryrequiresmatch) (2 methods), [`AmbiguousVariableName`](#class-ambiguousvariablename) (2 methods), [`DomainElementsIndistinguishableInSamples`](#class-domainelementsindistinguishableinsamples) (2 methods), [`AssignedValueHasNoRandomEventRepresentation`](#class-assignedvaluehasnorandomeventrepresentation) (2 methods), [`UnboundedParameterError`](#class-unboundedparametererror) (2 methods), [`AttributeNotParameterized`](#class-attributenotparameterized) (2 methods)

## Classes

### Class `WhereExpressionIsFirstOrder`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L24-L46`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L24-L46) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 6 test

Raised when a quantified `Where` expression is asked to be translated into a random
event, since a product algebra is propositional and constrains a fixed set of
variables instead of the objects a quantifier ranges over.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `where_expression` | `ConditionType` | *(required)* | The quantified expression that has no random event representation. |

#### `WhereExpressionIsFirstOrder.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L36-L40`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L36-L40) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WhereExpressionIsFirstOrder.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L42-L46`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L42-L46) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `WhereExpressionHasNoRandomEventRepresentation`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L50-L72`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L50-L72) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a part of a `Where` expression constrains something that no random event
variable stands for, for example a comparison between two variables.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `where_expression` | `ConditionType` | *(required)* | The expression that has no random event representation. |

#### `WhereExpressionHasNoRandomEventRepresentation.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L61-L66`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L61-L66) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `WhereExpressionHasNoRandomEventRepresentation.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L68-L72`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L68-L72) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `EmptyVariableDomain`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L76-L83`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L76-L83) | **Bases:** `InputError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `Variable` | *(required)* |  |

#### `EmptyVariableDomain.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L79-L80`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L79-L80) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `EmptyVariableDomain.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L82-L83`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L82-L83) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InvalidEllipsis`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L87-L102`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L87-L102) | **Bases:** `InputError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 2 test

Raised when an ellipsis stands for a value of a type that is not a leaf of the
parametrization.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `type_` | `type` | *(required)* | The type the ellipsis stands for. |

#### `InvalidEllipsis.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L98-L99`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L98-L99) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InvalidEllipsis.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L101-L102`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L101-L102) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ModelVariableNotBound`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L106-L128`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L106-L128) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when bindings are translated into a sample of a probabilistic model, but
neither the bindings nor the literal values of the match give a variable of the
model a value.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `krrood.random_events.variable.Variable` | *(required)* | The variable of the model that has no value. |

#### `ModelVariableNotBound.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L118-L122`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L118-L122) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ModelVariableNotBound.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L124-L128`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L124-L128) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ValueOutsideVariableDomain`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L132-L160`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L132-L160) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 6 test

Raised when bindings are translated into a sample of a probabilistic model, but a
value they give is outside the domain of a variable of the model, so no sample holds
it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `krrood.random_events.variable.Variable` | *(required)* | The variable of the model that has no value for the bound value. |
| `value` | `Any` | *(required)* | The bound value outside the domain of the variable. |

#### `ValueOutsideVariableDomain.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L149-L153`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L149-L153) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ValueOutsideVariableDomain.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L155-L160`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L155-L160) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `DoRequiresCausalCircuitModel`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L164-L184`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L164-L184) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 4 test

Raised when a match has a `cause` intervention but the model registry resolved a
model that is not a
`krrood.probabilistic_models.probabilistic_circuit.causal.causal_circuit.CausalCircuit`.

`cause` needs a registered causal graph to know what to cut when intervening; a
plain (non-causal) probabilistic model has no such graph.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `resolved_model` | `Any` | *(required)* |  |

#### `DoRequiresCausalCircuitModel.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L176-L181`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L176-L181) (6 LOC)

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

#### `DoRequiresCausalCircuitModel.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L183-L184`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L183-L184) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MultipleEffectVariablesNotSupported`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L188-L213`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L188-L213) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when a query declares more than one effect variable via
`causes_effect(...)`.

`krrood.probabilistic_models.probabilistic_circuit.causal.causal_circuit.CausalCircuit.backdoor_adjustment`
takes exactly one effect variable -- there is no multi-effect form of the
interventional computation to route a query with several through. Multiple
`cause` fields are fine: each candidate is searched independently and the one
that best explains the effect becomes the primary cause.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variables` | `list[krrood.random_events.variable.Variable]` | *(required)* | The declared effect variables. |

#### `MultipleEffectVariablesNotSupported.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L205-L210`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L205-L210) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MultipleEffectVariablesNotSupported.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L212-L213`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L212-L213) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `JointQueryAcrossClassesNotSupported`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L217-L257`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L217-L257) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 8 test

Raised when a probabilistic query (`probability_of(...)`, `average(...)`)
doesn't reference attributes of exactly one EQL class -- either none at all, e.g.
`probability_of(True)` (a content-free condition names no class, so there is no
model to resolve it against), or more than one, e.g. `average(x.A)` combined
with attributes of a second class in the same call, for
`x = variable(ClassOne)` and `y = variable(ClassTwo)`.

`distribution_of(...)` never raises this: it wraps a single `Match`, which is
always for one class by construction.

Every `krrood.parametrization.model_registries.ModelRegistry` resolves a
single model per class, so there is no established way to ground a query
referencing zero, or more than one, classes' models yet.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `owner_classes` | `set[type]` | *(required)* | The distinct owner classes found among the query's referenced attributes -- empty when it referenced none at all. |

#### `JointQueryAcrossClassesNotSupported.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L240-L251`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L240-L251) (12 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `len`, `', '.join`, `sorted`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `JointQueryAcrossClassesNotSupported.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L253-L257`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L253-L257) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `RelationalCircuitRegistryRequiresMatch`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L261-L289`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L261-L289) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when a
`krrood.parametrization.model_registries.RelationalCircuitRegistry` is asked
to resolve a model for parameters that aren't a
`krrood.parametrization.parameterizer.UnderspecifiedParameters` (i.e. not a
`Match`, directly or wrapped by `distribution_of(...)`) --
`probability_of(...)` and a bare `average(...)` build the lighter
`krrood.parametrization.parameterizer.ConditionParameters`/
`krrood.parametrization.parameterizer.SelectedAttributesParameters` instead,
which carry no match statement to ground.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parameters` | `Any` | *(required)* | The parameters that were given instead of an `UnderspecifiedParameters`. |

#### `RelationalCircuitRegistryRequiresMatch.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L279-L283`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L279-L283) (5 LOC)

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

#### `RelationalCircuitRegistryRequiresMatch.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L285-L289`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L285-L289) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `AmbiguousVariableName`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L293-L320`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L293-L320) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when several attributes of a match have the name of a variable of a
probabilistic model, so it is unclear which of them a sample of the variable sets.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `krrood.random_events.variable.Variable` | *(required)* | The variable of the model. |
| `attribute_matches` | `list[AttributeMatch]` | *(required)* | The attributes of the match that have the name of the variable. |

#### `AmbiguousVariableName.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L309-L314`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L309-L314) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `AmbiguousVariableName.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L316-L320`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L316-L320) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `DomainElementsIndistinguishableInSamples`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L324-L355`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L324-L355) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

Raised when two elements of the domain of a symbolic variable have hashes that a
sample of a probabilistic model cannot tell apart.

A sample holds a hash as a float, which rounds hashes larger than `2**53`, so
close hashes become the same value.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `variable` | `krrood.random_events.variable.Variable` | *(required)* | The symbolic variable. |
| `elements` | `list[Hashable]` | *(required)* | The elements of the domain whose hashes become the same value in a sample. |

#### `DomainElementsIndistinguishableInSamples.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L343-L348`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L343-L348) (6 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `DomainElementsIndistinguishableInSamples.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L350-L355`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L350-L355) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `AssignedValueHasNoRandomEventRepresentation`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L359-L382`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L359-L382) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when an attribute of a match is assigned an expression that no random event
variable can stand for, so its value could neither be sampled nor conditioned on.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `attribute_match` | `AttributeMatch` | *(required)* | The attribute whose assigned expression has no random event representation. |

#### `AssignedValueHasNoRandomEventRepresentation.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L370-L376`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L370-L376) (7 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `AssignedValueHasNoRandomEventRepresentation.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L378-L382`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L378-L382) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnboundedParameterError`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L386-L407`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L386-L407) | **Bases:** `ProbabilisticModelException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 5 prod, 10 test

Raised when a uniform prior is asked for a parameter that the statement's `where`
conditions do not bound from below and above.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `parameter_name` | `str` | *(required)* | The parameter without bounds. |

#### `UnboundedParameterError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L397-L401`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L397-L401) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnboundedParameterError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L403-L407`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L403-L407) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `AttributeNotParameterized`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L411-L429`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L411-L429) | **Bases:** `InputError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the random events variable of an attribute is requested from a query
that has no variable for that attribute.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `attribute` | `MappedVariable` | *(required)* | The attribute that has no variable. |

#### `AttributeNotParameterized.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L422-L423`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L422-L423) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `AttributeNotParameterized.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py:L425-L429`](../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/exceptions.py#L425-L429) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
