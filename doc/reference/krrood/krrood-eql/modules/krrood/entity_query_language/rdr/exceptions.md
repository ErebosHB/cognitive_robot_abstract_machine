[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-eql`)](../../../../README.md)

# Module `krrood.entity_query_language.rdr.exceptions`

- **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py) (184 lines)
- **Package / Subpackage:** `krrood/krrood-eql`
- **Definitions:** 7 classes, 0 top-level functions, 14 total functions/methods (14 active, 0 test-only, 0 unreferenced)

## Overview

Defines 7 structured `DataclassException` types specific to the EQL-native Ripple-Down Rules subsystem: `AmbiguousBranchSemanticsError`, `NoInferenceTarget`, `MultipleInferenceTargets`, `UnsupportedInferenceTarget`, `UndeclaredInferenceTarget`, `EmptyRuleTreeError`, and `MissingAddConclusionError`, each providing contextual `error_message()` and `suggest_correction()` diagnostics.

> **Module docstring:** Exceptions raised by the EQL-RDR subsystem.

## Contents

- **Classes:** [`AmbiguousBranchSemanticsError`](#class-ambiguousbranchsemanticserror) (2 methods), [`NoInferenceTarget`](#class-noinferencetarget) (2 methods), [`MultipleInferenceTargets`](#class-multipleinferencetargets) (2 methods), [`UnsupportedInferenceTarget`](#class-unsupportedinferencetarget) (2 methods), [`UndeclaredInferenceTarget`](#class-undeclaredinferencetarget) (2 methods), [`EmptyRuleTreeError`](#class-emptyruletreeerror) (2 methods), [`MissingAddConclusionError`](#class-missingaddconclusionerror) (2 methods)

## Classes

### Class `AmbiguousBranchSemanticsError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py:L18-L44`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py#L18-L44) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Two or more branch-semantics classes are equally specific for the same conclusion
selector, so the winner would otherwise be decided by declaration order.

Surfaced as an error so an accidental overlap is caught rather than masked.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `selector` | `object` | *(required)* | The conclusion selector node being dispatched when the collision occurred. |
| `candidates` | `list[type]` | *(required)* | The equally-specific branch-semantics classes that collided. |

#### `AmbiguousBranchSemanticsError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py:L36-L38`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py#L36-L38) (3 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `type`, `', '.join`, `sorted`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `AmbiguousBranchSemanticsError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py:L40-L44`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py#L40-L44) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoInferenceTarget`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py:L51-L65`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py#L51-L65) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when an underspecified `Match` has no `...` attribute to infer.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `case_type` | `type` | *(required)* | The type whose instances were queried. |

#### `NoInferenceTarget.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py:L61-L62`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py#L61-L62) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoInferenceTarget.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py:L64-L65`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py#L64-L65) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MultipleInferenceTargets`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py:L69-L86`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py#L69-L86) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a single-class RDR is handed more than one `...` attribute.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `attribute_names` | `list[str]` | *(required)* | The names of the attributes that were all marked with `...`. |

#### `MultipleInferenceTargets.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py:L79-L83`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py#L79-L83) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MultipleInferenceTargets.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py:L85-L86`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py#L85-L86) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnsupportedInferenceTarget`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py:L90-L116`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py#L90-L116) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when an `...` attribute is an unbounded iterable.

> **Note:**
    Inferring an unbounded-iterable (multi-valued) attribute is not currently
    supported; it is planned as a future feature of `MultiClassRDR`.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `case_type` | `type` | *(required)* | The type whose instances were queried. |
| `attribute_name` | `str` | *(required)* | The name of the unbounded-iterable attribute that was marked with `...`. |

#### `UnsupportedInferenceTarget.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py:L109-L113`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py#L109-L113) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnsupportedInferenceTarget.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py:L115-L116`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py#L115-L116) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UndeclaredInferenceTarget`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py:L120-L146`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py#L120-L146) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

Raised when an `...` attribute is not a declared field of the case type, so the
shape of the value to infer is unknown.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `case_type` | `type` | *(required)* | The type whose instances were queried. |
| `attribute_name` | `str` | *(required)* | The name of the attribute that was marked with `...`. |

#### `UndeclaredInferenceTarget.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py:L136-L140`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py#L136-L140) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UndeclaredInferenceTarget.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py:L142-L146`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py#L142-L146) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `EmptyRuleTreeError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py:L153-L162`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py#L153-L162) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when serializing an RDR that has no rules yet.

#### `EmptyRuleTreeError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py:L158-L159`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py#L158-L159) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `EmptyRuleTreeError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py:L161-L162`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py#L161-L162) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingAddConclusionError`

**Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py:L169-L184`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py#L169-L184) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Raised when saving a rule whose condition holds no `Add` conclusion, so the saved
module has no value for the rule to conclude.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `condition` | `Any` | *(required)* | The rule's condition. |

#### `MissingAddConclusionError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py:L180-L181`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py#L180-L181) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingAddConclusionError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py:L183-L184`](../../../../../../../../krrood/krrood-eql/src/krrood/entity_query_language/rdr/exceptions.py#L183-L184) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
