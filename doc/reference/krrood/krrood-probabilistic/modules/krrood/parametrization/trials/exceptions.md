[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic`)](../../../../README.md)

# Module `krrood.parametrization.trials.exceptions`

- **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/exceptions.py`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/exceptions.py) (92 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic`
- **Definitions:** 3 classes, 0 top-level functions, 6 total functions/methods (6 active, 0 test-only, 0 unreferenced)

## Overview

Defines three `DataclassException` classes for the trial-learning workflow: `InformedFieldMissing` (invalid dataclass field mapping), `NoSuccessfulTrials` (attempting to fit a success-focused proposal without positive trials), and `OutcomeDidNotVaryInPilot` (constant pilot outcomes).

> **Module docstring:** What goes wrong when finding out by trials what makes a behaviour succeed.

## Contents

- **Classes:** [`InformedFieldMissing`](#class-informedfieldmissing) (2 methods), [`NoSuccessfulTrials`](#class-nosuccessfultrials) (2 methods), [`OutcomeDidNotVaryInPilot`](#class-outcomedidnotvaryinpilot) (2 methods)

## Classes

### Class `InformedFieldMissing`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/exceptions.py:L15-L35`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/exceptions.py#L15-L35) | **Bases:** `InputError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when parameters are declared to inform a field that their action does not
declare.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `owner` | `type` | *(required)* | The dataclass of the action. |
| `field_name` | `str` | *(required)* | The name of the field that it does not declare. |

#### `InformedFieldMissing.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/exceptions.py:L31-L32`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/exceptions.py#L31-L32) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `InformedFieldMissing.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/exceptions.py:L34-L35`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/exceptions.py#L34-L35) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `NoSuccessfulTrials`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/exceptions.py:L42-L60`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/exceptions.py#L42-L60) | **Bases:** `InputError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when the next trials are to be drawn near successful trials, but none
succeeded.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_trials` | `int` | *(required)* | How many trials there were. |

#### `NoSuccessfulTrials.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/exceptions.py:L53-L54`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/exceptions.py#L53-L54) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `NoSuccessfulTrials.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/exceptions.py:L56-L60`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/exceptions.py#L56-L60) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `OutcomeDidNotVaryInPilot`

**Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/exceptions.py:L67-L92`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/exceptions.py#L67-L92) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when every pilot trial of a campaign came out the same, such as when success
is judged in a way no trial can pass, so the campaign would learn nothing.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `number_of_trials` | `int` | *(required)* | How many pilot trials were tried. |
| `succeeded` | `bool` | *(required)* | Whether every pilot trial succeeded or every one failed. |

#### `OutcomeDidNotVaryInPilot.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/exceptions.py:L83-L85`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/exceptions.py#L83-L85) (3 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `OutcomeDidNotVaryInPilot.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic/src/krrood/parametrization/trials/exceptions.py:L87-L92`](../../../../../../../../krrood/krrood-probabilistic/src/krrood/parametrization/trials/exceptions.py#L87-L92) (6 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
