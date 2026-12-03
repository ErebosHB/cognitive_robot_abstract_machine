[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-rdr`)](../../../README.md)

# Module `krrood.ripple_down_rules.exceptions`

- **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py) (173 lines)
- **Package / Subpackage:** `krrood/krrood-rdr`
- **Definitions:** 7 classes, 0 top-level functions, 14 total functions/methods (14 active, 0 test-only, 0 unreferenced)

## Overview

Defines seven `DataclassException` / `InputError` types raised across RDR model loading, expert persistence, interactive shell execution, and expression building: `RDRLoadError`, `NoSavePathFoundForExpertAnswers`, `NoLoadPathFoundForExpertAnswers`, `NonInteractiveTerminalError`, `NoDistinguishingAttributeFound`, `OracleCannotInferConclusionWithoutTarget`, and `NoUserInputOrConclusionForCallableExpression`.

> **Module docstring:** The errors raised while building, fitting and using ripple down rules.

## Contents

- **Classes:** [`RDRLoadError`](#class-rdrloaderror) (2 methods), [`NoSavePathFoundForExpertAnswers`](#class-nosavepathfoundforexpertanswers) (2 methods), [`NoLoadPathFoundForExpertAnswers`](#class-noloadpathfoundforexpertanswers) (2 methods), [`NonInteractiveTerminalError`](#class-noninteractiveterminalerror) (2 methods), [`NoDistinguishingAttributeFound`](#class-nodistinguishingattributefound) (2 methods), [`OracleCannotInferConclusionWithoutTarget`](#class-oraclecannotinferconclusionwithouttarget) (2 methods), [`NoUserInputOrConclusionForCallableExpression`](#class-nouserinputorconclusionforcallableexpression) (2 methods)

## Classes

### Class `RDRLoadError`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py:L19-L38`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py#L19-L38) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when there is an error loading the RDR model.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `model_name` | `str` | *(required)* | The name of the model that failed to load. |
| `model_path` | `str` | *(required)* | The path to the model that failed to load. |

#### `RDRLoadError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py:L34-L35`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py#L34-L35) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RDRLoadError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py:L37-L38`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py#L37-L38) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoSavePathFoundForExpertAnswers`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py:L42-L59`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py#L42-L59) | **Bases:** `InputError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Exception raised when no save path is found for expert answers.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expert` | `Expert` | *(required)* | The expert for which no save path is found. |

#### `NoSavePathFoundForExpertAnswers.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py:L52-L56`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py#L52-L56) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoSavePathFoundForExpertAnswers.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py:L58-L59`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py#L58-L59) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoLoadPathFoundForExpertAnswers`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py:L63-L80`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py#L63-L80) | **Bases:** `InputError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

Exception raised when no load path is found for expert answers.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `expert` | `Expert` | *(required)* | The expert for which no load path is found. |

#### `NoLoadPathFoundForExpertAnswers.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py:L73-L77`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py#L73-L77) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoLoadPathFoundForExpertAnswers.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py:L79-L80`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py#L79-L80) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NonInteractiveTerminalError`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py:L84-L101`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py#L84-L101) | **Bases:** `InputError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the embedded Ipython expert shell is started without an interactive
terminal attached to stdin, since it would then have no way to prompt for input.

#### `NonInteractiveTerminalError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py:L90-L94`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py#L90-L94) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NonInteractiveTerminalError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py:L96-L101`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py#L96-L101) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoDistinguishingAttributeFound`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py:L105-L133`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py#L105-L133) | **Bases:** `InputError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised by `krrood.ripple_down_rules.experts.Oracle` when none of a case's
simple (bool/int/float/str/None) attributes differ from the corner case it conflicts
with, so no differentiating condition can be constructed for it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `case` | `Any` | *(required)* | The case being classified. |
| `corner_case` | `Any` | *(required)* | The corner case that the rule under refinement was created from. |

#### `NoDistinguishingAttributeFound.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py:L122-L126`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py#L122-L126) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoDistinguishingAttributeFound.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py:L128-L133`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py#L128-L133) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `OracleCannotInferConclusionWithoutTarget`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py:L137-L159`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py#L137-L159) | **Bases:** `InputError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised by `krrood.ripple_down_rules.experts.Oracle` when asked for a
conclusion on a case query with no known target value: the oracle only ever
describes a target it is already given, it never guesses one.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `case_query` | `CaseQuery` | *(required)* | The case query with no known target value. |

#### `OracleCannotInferConclusionWithoutTarget.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py:L149-L153`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py#L149-L153) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `OracleCannotInferConclusionWithoutTarget.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py:L155-L159`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py#L155-L159) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoUserInputOrConclusionForCallableExpression`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py:L163-L173`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py#L163-L173) | **Bases:** `InputError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a callable expression is given neither the expert's source code nor a
conclusion, so it has nothing to evaluate.

#### `NoUserInputOrConclusionForCallableExpression.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py:L169-L170`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py#L169-L170) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoUserInputOrConclusionForCallableExpression.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py:L172-L173`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/exceptions.py#L172-L173) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
