[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.verbalization.exceptions`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py) (182 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 6 classes, 0 top-level functions, 12 total functions/methods (12 active, 0 test-only, 0 unreferenced)

## Overview

Defines 6 `DataclassException` classes for the verbalization subsystem: `PredicateFragmentRequiredError`, `NonFragmentPredicateError`, `UnverbalizableExpressionError`, `UnloweredFragmentError`, `UndeclaredFormPositionError`, and `UnknownAggregatorError`.

> **Module docstring:** Custom exceptions raised by the EQL verbalization subsystem.

Each is a `krrood.exceptions.DataclassException` — a dataclass exception that
carries the structured cause as fields and composes its human-readable message from
`error_message()` / `suggest_correction()` — so the failure data is inspectable (not
only a formatted string), consistent with the rest of krrood.

## Contents

- **Classes:** [`PredicateFragmentRequiredError`](#class-predicatefragmentrequirederror) (2 methods), [`NonFragmentPredicateError`](#class-nonfragmentpredicateerror) (2 methods), [`UnverbalizableExpressionError`](#class-unverbalizableexpressionerror) (2 methods), [`UnloweredFragmentError`](#class-unloweredfragmenterror) (2 methods), [`UndeclaredFormPositionError`](#class-undeclaredformpositionerror) (2 methods), [`UnknownAggregatorError`](#class-unknownaggregatorerror) (2 methods)

## Classes

### Class `PredicateFragmentRequiredError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py:L30-L53`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py#L30-L53) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

A `krrood.entity_query_language.predicate.Verbalizable` predicate was verbalized without
implementing `_verbalization_fragment_`. A predicate must state its surface as a structured
fragment clause (there is no name-based string fallback), so the omission is an error rather than
a degraded *"a HasHighSalary, where …"* rendering.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `InstantiatedVariable` | *(required)* | The instantiated predicate whose type supplies no verbalization fragment. |

#### `PredicateFragmentRequiredError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py:L43-L47`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py#L43-L47) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `PredicateFragmentRequiredError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py:L49-L53`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py#L49-L53) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NonFragmentPredicateError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py:L57-L86`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py#L57-L86) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

A predicate's `_verbalization_fragment_` returned something that is not a
`VerbalizationFragment` (e.g. a leftover format string).

Fragments are required so the surface composes with the realisation passes
(negation, coreference, morphology).

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `predicate_type` | `type` | *(required)* | The predicate type whose hook returned a non-fragment. |
| `returned` | `object` | *(required)* | The non-fragment value the hook returned. |

#### `NonFragmentPredicateError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py:L76-L80`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py#L76-L80) (5 LOC)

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

#### `NonFragmentPredicateError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py:L82-L86`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py#L82-L86) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnverbalizableExpressionError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py:L90-L110`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py#L90-L110) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 4 test

No grammar rule covers an EQL construct — a coverage gap, surfaced as an error
rather than silently degrading the node to its class name.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `SymbolicExpression` | *(required)* | The EQL expression no grammar rule matched. |

#### `UnverbalizableExpressionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py:L101-L105`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py#L101-L105) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`, `getattr`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnverbalizableExpressionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py:L107-L110`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py#L107-L110) (4 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnloweredFragmentError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py:L114-L132`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py#L114-L132) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A fragment kind with no fold handler reached a renderer — a realisation pass was
skipped, leaving an un-lowered `NounPhrase` or `PossessiveChain` in the tree.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `fragment` | `VerbalizationFragment` | *(required)* | The un-lowered fragment that reached the renderer. |

#### `UnloweredFragmentError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py:L125-L129`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py#L125-L129) (5 LOC)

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

#### `UnloweredFragmentError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py:L131-L132`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py#L131-L132) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UndeclaredFormPositionError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py:L136-L156`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py#L136-L156) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A concrete :class:`~krrood.entity_query_language.verbalization.grammar.conditions.pl
acement.ConditionForm` subclass did not declare its `position` class variable —
caught at class-definition time rather than as a silent `AttributeError` deep in
`place`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `form` | `type[ConditionForm]` | *(required)* | The condition-form subclass missing its `position`. |

#### `UndeclaredFormPositionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py:L149-L153`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py#L149-L153) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UndeclaredFormPositionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py:L155-L156`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py#L155-L156) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnknownAggregatorError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py:L160-L182`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py#L160-L182) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

An aggregator type has no verbalization phrase — a coverage gap surfaced when a new
`krrood.entity_query_language.operators.aggregators.Aggregator` subtype is
added without a matching entry in :class:`~krrood.entity_query_language.verbalizatio
n.vocabulary.english.Aggregations`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `aggregator_type` | `type[Aggregator]` | *(required)* | The aggregator type that maps to no aggregation phrase. |

#### `UnknownAggregatorError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py:L173-L176`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py#L173-L176) (4 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnknownAggregatorError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py:L178-L182`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/verbalization/exceptions.py#L178-L182) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
