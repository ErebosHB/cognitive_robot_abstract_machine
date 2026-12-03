[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-planning`)](../../../README.md)

# Module `krrood.planning.exceptions`

- **Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py) (318 lines)
- **Package / Subpackage:** `krrood/krrood-planning`
- **Definitions:** 11 classes, 0 top-level functions, 22 total functions/methods (22 active, 0 test-only, 0 unreferenced)

## Overview

Defines eleven `DataclassException` subclasses covering all validation and execution errors across fact parsing, effect evaluation, and action application. Groups errors into fact violations (`ConditionIsNotAFact`, `ComparisonIsNotAnEquality`, `FactHasVariables`, `MissingGroundTerm`, `AssignmentBypassesSetter`, `AssignedValueHasWrongType`, `ConflictingAssignments`), collection insertion errors (`InsertedElementHasWrongType`, `ValueIsNotACollection`), and action applicability failures (`KnowledgeActionIsNotApplicable`, `KnowledgeActionParameterIsRemoved`).

> **Module docstring:** Errors raised while building states and applying actions to them.

## Contents

- **Classes:** [`ConditionIsNotAFact`](#class-conditionisnotafact) (2 methods), [`ComparisonIsNotAnEquality`](#class-comparisonisnotanequality) (2 methods), [`FactHasVariables`](#class-facthasvariables) (2 methods), [`MissingGroundTerm`](#class-missinggroundterm) (2 methods), [`AssignmentBypassesSetter`](#class-assignmentbypassessetter) (2 methods), [`AssignedValueHasWrongType`](#class-assignedvaluehaswrongtype) (2 methods), [`ConflictingAssignments`](#class-conflictingassignments) (2 methods), [`InsertedElementHasWrongType`](#class-insertedelementhaswrongtype) (2 methods), [`ValueIsNotACollection`](#class-valueisnotacollection) (2 methods), [`KnowledgeActionIsNotApplicable`](#class-knowledgeactionisnotapplicable) (2 methods), [`KnowledgeActionParameterIsRemoved`](#class-knowledgeactionparameterisremoved) (2 methods)

## Classes

### Class `ConditionIsNotAFact`

**Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L23-L40`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L23-L40) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

A condition that does not fix the value of a ground term was given as a fact.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `condition` | `Any` | *(required)* | The condition that was given. |

#### `ConditionIsNotAFact.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L33-L34`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L33-L34) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`
- Overridden by: `krrood.planning.exceptions.ComparisonIsNotAnEquality.error_message`

#### `ConditionIsNotAFact.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L36-L40`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L36-L40) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
- Overridden by: `krrood.planning.exceptions.ComparisonIsNotAnEquality.suggest_correction`

### Class `ComparisonIsNotAnEquality`

**Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L44-L66`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L44-L66) | **Bases:** `ConditionIsNotAFact` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

A fact compares a ground term by other than equality, which constrains its value
without fixing it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `condition` | `Comparator` | *(required)* | The comparison that was given. |

#### `ComparisonIsNotAnEquality.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L55-L59`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L55-L59) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.planning.exceptions.ConditionIsNotAFact.error_message`, `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ComparisonIsNotAnEquality.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L61-L66`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L61-L66) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.planning.exceptions.ConditionIsNotAFact.suggest_correction`, `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `FactHasVariables`

**Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L70-L89`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L70-L89) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

The one ground term of a fact was asked for, but the fact names a variable, so it
stands for one ground term per binding.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expression` | `SymbolicExpression` | *(required)* | The expression of the fact, which has an operand that is not a literal. |

#### `FactHasVariables.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L81-L82`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L81-L82) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `FactHasVariables.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L84-L89`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L84-L89) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingGroundTerm`

**Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L93-L108`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L93-L108) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

A fact gives a value to a ground term that does not exist, such as an attribute the
instance does not have.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `term` | `GroundTerm` | *(required)* | The ground term that does not exist. |

#### `MissingGroundTerm.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L104-L105`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L104-L105) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingGroundTerm.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L107-L108`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L107-L108) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `AssignmentBypassesSetter`

**Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L112-L133`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L112-L133) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

A fact gives a value to a ground term that live objects set through code of their
own class, such as a property setter, which a state never runs.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `term` | `GroundTerm` | *(required)* | The ground term whose setting runs code. |

#### `AssignmentBypassesSetter.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L123-L127`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L123-L127) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `AssignmentBypassesSetter.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L129-L133`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L129-L133) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `AssignedValueHasWrongType`

**Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L137-L160`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L137-L160) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

A fact or effect gives a ground term a value of another type than the class diagram
declares for it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `term` | `GroundTerm` | *(required)* | The ground term that was given the value. |
| `value` | `Any` | *(required)* | The value it was given. |

#### `AssignedValueHasWrongType.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L153-L157`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L153-L157) (5 LOC)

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

#### `AssignedValueHasWrongType.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L159-L160`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L159-L160) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ConflictingAssignments`

**Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L164-L196`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L164-L196) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

One effect gives a ground term two different values under different bindings.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `term` | `GroundTerm` | *(required)* | The ground term given both values. |
| `first_value` | `Any` | *(required)* | The value one binding gives it. |
| `second_value` | `Any` | *(required)* | The different value a later binding gives it. |

#### `ConflictingAssignments.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L184-L188`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L184-L188) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ConflictingAssignments.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L190-L196`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L190-L196) (7 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `InsertedElementHasWrongType`

**Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L203-L228`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L203-L228) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

An effect inserts an element of another type than the class diagram declares for the
elements of a ground term's collection, or into a ground term the class diagram does
not declare a collection.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `term` | `GroundTerm` | *(required)* | The ground term whose collection the element is inserted into. |
| `element` | `Any` | *(required)* | The inserted element. |

#### `InsertedElementHasWrongType.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L220-L225`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L220-L225) (6 LOC)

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

#### `InsertedElementHasWrongType.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L227-L228`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L227-L228) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `ValueIsNotACollection`

**Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L232-L258`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L232-L258) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

An effect inserts an element into a ground term whose value is not a collection of
elements.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `collection` | `SymbolicExpression` | *(required)* | The expression the effect inserts into. |
| `value` | `Any` | *(required)* | The value of the expression, which is not a collection. |

#### `ValueIsNotACollection.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L248-L252`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L248-L252) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `ValueIsNotACollection.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L254-L258`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L254-L258) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `KnowledgeActionIsNotApplicable`

**Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L265-L290`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L265-L290) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 5 test

A ground action was applied in a state that does not satisfy its precondition.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `action` | `AssertiveKnowledgeAction` | *(required)* | The action that was applied. |
| `failed_conditions` | `list[SymbolicExpression]` | *(required)* | The parts of the precondition that do not hold in the state. |

#### `KnowledgeActionIsNotApplicable.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L280-L284`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L280-L284) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `', '.join`, `str`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `KnowledgeActionIsNotApplicable.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L286-L290`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L286-L290) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `KnowledgeActionParameterIsRemoved`

**Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L294-L318`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L294-L318) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

A ground action was applied in a state that removes an object one of its parameters
holds.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `action` | `AssertiveKnowledgeAction` | *(required)* | The action that was applied. |
| `removed_objects` | `list[Any]` | *(required)* | The parameter values the state removes. |

#### `KnowledgeActionParameterIsRemoved.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L310-L312`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L310-L312) (3 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `', '.join`, `repr`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `KnowledgeActionParameterIsRemoved.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-planning/src/krrood/planning/exceptions.py:L314-L318`](../../../../../../../krrood/krrood-planning/src/krrood/planning/exceptions.py#L314-L318) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
