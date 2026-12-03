[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../../README.md)

# Module `krrood.development_tools.issue_forms.exceptions`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/exceptions.py`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/exceptions.py) (60 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 2 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Defines `UnknownIssueForm` and `UnknownTextArea` `DataclassException` subclasses raised when `krrood issue-answer` or `RepositoryIssueForms` looks up an unregistered issue form name or field identifier.

> **Module docstring:** Exceptions raised when looking up issue forms and their fields.

## Contents

- **Classes:** [`UnknownIssueForm`](#class-unknownissueform) (2 methods), [`UnknownTextArea`](#class-unknowntextarea) (2 methods)

## Classes

### Class `UnknownIssueForm`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/exceptions.py:L13-L32`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/exceptions.py#L13-L32) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when no issue form krrood ships or the repository declares has a name.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The name looked for. |
| `known_names` | `list[str]` | *(required)* | The names of every form there is. |

#### `UnknownIssueForm.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/exceptions.py:L28-L29`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/exceptions.py#L28-L29) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnknownIssueForm.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/exceptions.py:L31-L32`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/exceptions.py#L31-L32) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnknownTextArea`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/exceptions.py:L36-L60`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/exceptions.py#L36-L60) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when no text area of an issue form has an identifier.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `form_name` | `str` | *(required)* | The name of the form looked in. |
| `identifier` | `str` | *(required)* | The identifier looked for. |
| `known_identifiers` | `list[str]` | *(required)* | The identifiers of every text area of the form. |

#### `UnknownTextArea.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/exceptions.py:L56-L57`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/exceptions.py#L56-L57) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnknownTextArea.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/exceptions.py:L59-L60`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/exceptions.py#L59-L60) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
