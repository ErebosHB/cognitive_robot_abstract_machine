[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../README.md)

# Module `krrood.development_tools.exceptions`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py) (106 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 4 classes, 0 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Defines `DataclassException` subclasses for `krrood-development-tools`: `FormatterNotInstalled`, `GitCommandFailed`, `RuffCheckFailed`, and `UnknownContinuousIntegrationLibraryError` (also subclassing `ValueError`).

> **Module docstring:** Exceptions raised by the development tools.

## Contents

- **Classes:** [`FormatterNotInstalled`](#class-formatternotinstalled) (2 methods), [`GitCommandFailed`](#class-gitcommandfailed) (2 methods), [`RuffCheckFailed`](#class-ruffcheckfailed) (2 methods), [`UnknownContinuousIntegrationLibraryError`](#class-unknowncontinuousintegrationlibraryerror) (2 methods)

## Classes

### Class `FormatterNotInstalled`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py:L14-L29`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py#L14-L29) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when a formatting tool the formatter runs is not installed for the running
interpreter.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tool_module` | `str` | *(required)* | The module the missing tool runs under. |

#### `FormatterNotInstalled.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py:L25-L26`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py#L25-L26) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `FormatterNotInstalled.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py:L28-L29`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py#L28-L29) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `GitCommandFailed`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py:L33-L52`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py#L33-L52) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 3 test

Raised when a git command the development tools depend on exits with an error.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `arguments` | `tuple[str, ...]` | *(required)* | The git subcommand and its arguments, as invoked. |
| `standard_error` | `str` | *(required)* | What git printed to its error stream. |

#### `GitCommandFailed.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py:L48-L49`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py#L48-L49) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `' '.join`, `self.standard_error.strip`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `GitCommandFailed.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py:L51-L52`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py#L51-L52) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `RuffCheckFailed`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py:L56-L75`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py#L56-L75) | **Bases:** `DataclassException` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Raised when ruff exits with an error instead of reporting what it found in a file.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `path` | `Path` | *(required)* | The file ruff was asked to check. |
| `standard_error` | `str` | *(required)* | What ruff printed to its error stream. |

#### `RuffCheckFailed.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py:L71-L72`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py#L71-L72) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `self.standard_error.strip`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `RuffCheckFailed.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py:L74-L75`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py#L74-L75) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `UnknownContinuousIntegrationLibraryError`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py:L79-L106`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py#L79-L106) | **Bases:** `DataclassException`, `ValueError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 2 test

Raised when a CI job layout names a library the repository has no tests of.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `section` | `str` | *(required)* | The shared job or the table of the layout that names the library. |
| `library_names` | `tuple[str, ...]` | *(required)* | The libraries it names that have no tests. |
| `known_library_names` | `tuple[str, ...]` | *(required)* | The libraries the repository has tests of. |

#### `UnknownContinuousIntegrationLibraryError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py:L99-L103`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py#L99-L103) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnknownContinuousIntegrationLibraryError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py:L105-L106`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/exceptions.py#L105-L106) (2 LOC)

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
