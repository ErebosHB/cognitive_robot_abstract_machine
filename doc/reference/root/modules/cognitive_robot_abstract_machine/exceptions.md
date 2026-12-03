[Master Index](../../../README.md) / [Package Guide (`root`)](../../README.md)

# Module `cognitive_robot_abstract_machine.exceptions`

- **Source:** [`cognitive_robot_abstract_machine/exceptions.py`](../../../../../cognitive_robot_abstract_machine/exceptions.py) (171 lines)
- **Package / Subpackage:** `root/cognitive_robot_abstract_machine`
- **Definitions:** 6 classes, 0 top-level functions, 12 total functions/methods (12 active, 0 test-only, 0 unreferenced)

## Overview

Repository checkout and ORM-generation exception hierarchy, all implemented as dataclasses inheriting from `krrood.exceptions.DataclassException` (providing both `error_message` and `suggest_correction`) alongside standard built-in exception mixins (`FileNotFoundError`, `RuntimeError`, `ValueError`, `KeyError`). It models missing `generate_orm.py` scripts (`MissingORMGeneratorError`), failed generator subprocess runs (`OrmGenerationFailedError`), invalid or missing `--orm-build` / `CRAM_ORM_BUILD` options (`MissingORMBuildChoiceError`, `UnknownORMBuildChoiceError`), unknown ORM package lookups (`UnknownOrmPackageError`), and cyclic or unresolvable ORM build graphs (`UnorderableOrmInterfacesError`).

> **Module docstring:** Errors raised while working with the repository checkout itself.

## Contents

- **Classes:** [`MissingORMGeneratorError`](#class-missingormgeneratorerror) (2 methods), [`OrmGenerationFailedError`](#class-ormgenerationfailederror) (2 methods), [`MissingORMBuildChoiceError`](#class-missingormbuildchoiceerror) (2 methods), [`UnknownORMBuildChoiceError`](#class-unknownormbuildchoiceerror) (2 methods), [`UnknownOrmPackageError`](#class-unknownormpackageerror) (2 methods), [`UnorderableOrmInterfacesError`](#class-unorderableorminterfaceserror) (2 methods)

## Classes

### Class `MissingORMGeneratorError`

**Source:** [`cognitive_robot_abstract_machine/exceptions.py:L14-L36`](../../../../../cognitive_robot_abstract_machine/exceptions.py#L14-L36) | **Bases:** `DataclassException`, `FileNotFoundError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when the script that generates a package's ORM interface is not there.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `package_name` | `str` | *(required)* | Name of the package whose generator is missing. |
| `path` | `Path` | *(required)* | Where the generator was looked for. |

#### `MissingORMGeneratorError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cognitive_robot_abstract_machine/exceptions.py:L29-L30`](../../../../../cognitive_robot_abstract_machine/exceptions.py#L29-L30) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingORMGeneratorError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cognitive_robot_abstract_machine/exceptions.py:L32-L36`](../../../../../cognitive_robot_abstract_machine/exceptions.py#L32-L36) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `OrmGenerationFailedError`

**Source:** [`cognitive_robot_abstract_machine/exceptions.py:L40-L65`](../../../../../cognitive_robot_abstract_machine/exceptions.py#L40-L65) | **Bases:** `DataclassException`, `RuntimeError` | **Decorators:** `@dataclass` | **Class references:** 3 prod, 3 test

Raised when a package's ORM interface generator exits without having built it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `package_name` | `str` | *(required)* | Name of the package whose generator failed. |
| `output` | `str` | *(required)* | What the generator wrote before it gave up, empty when it wrote straight to the terminal rather than into this report. |

#### `OrmGenerationFailedError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cognitive_robot_abstract_machine/exceptions.py:L56-L60`](../../../../../cognitive_robot_abstract_machine/exceptions.py#L56-L60) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `OrmGenerationFailedError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cognitive_robot_abstract_machine/exceptions.py:L62-L65`](../../../../../cognitive_robot_abstract_machine/exceptions.py#L62-L65) (4 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`

### Class `MissingORMBuildChoiceError`

**Source:** [`cognitive_robot_abstract_machine/exceptions.py:L69-L89`](../../../../../cognitive_robot_abstract_machine/exceptions.py#L69-L89) | **Bases:** `DataclassException`, `ValueError` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 4 test

Raised when a test run names the option that says when to build the ORM interfaces
without saying which choice it means.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `option` | `str` | *(required)* | The option that was left without a choice. |
| `choices` | `tuple[str, ...]` | *(required)* | The choices it accepts. |

#### `MissingORMBuildChoiceError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cognitive_robot_abstract_machine/exceptions.py:L85-L86`](../../../../../cognitive_robot_abstract_machine/exceptions.py#L85-L86) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `MissingORMBuildChoiceError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cognitive_robot_abstract_machine/exceptions.py:L88-L89`](../../../../../cognitive_robot_abstract_machine/exceptions.py#L88-L89) (2 LOC)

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

### Class `UnknownORMBuildChoiceError`

**Source:** [`cognitive_robot_abstract_machine/exceptions.py:L93-L122`](../../../../../cognitive_robot_abstract_machine/exceptions.py#L93-L122) | **Bases:** `DataclassException`, `ValueError` | **Decorators:** `@dataclass` | **Class references:** 0 prod, 5 test

Raised when a test run says to build the ORM interfaces at a time that does not
exist.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `source` | `str` | *(required)* | Where the choice was read, such as the option or the environment variable stating it. |
| `choice` | `str` | *(required)* | What it said, which names no time to build at. |
| `choices` | `tuple[str, ...]` | *(required)* | The choices it accepts. |

#### `UnknownORMBuildChoiceError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cognitive_robot_abstract_machine/exceptions.py:L115-L119`](../../../../../cognitive_robot_abstract_machine/exceptions.py#L115-L119) (5 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnknownORMBuildChoiceError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cognitive_robot_abstract_machine/exceptions.py:L121-L122`](../../../../../cognitive_robot_abstract_machine/exceptions.py#L121-L122) (2 LOC)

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

### Class `UnknownOrmPackageError`

**Source:** [`cognitive_robot_abstract_machine/exceptions.py:L126-L146`](../../../../../cognitive_robot_abstract_machine/exceptions.py#L126-L146) | **Bases:** `DataclassException`, `KeyError` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when the ORM interfaces of a package are asked for, but no interface of the
workspace belongs to it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `package_name` | `str` | *(required)* | Name of the package asked for. |
| `known_package_names` | `tuple[str, ...]` | *(required)* | Names of the packages the workspace holds an interface of. |

#### `UnknownOrmPackageError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cognitive_robot_abstract_machine/exceptions.py:L142-L143`](../../../../../cognitive_robot_abstract_machine/exceptions.py#L142-L143) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation:** Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — A human-readable description of what went wrong.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.error_message`

#### `UnknownOrmPackageError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cognitive_robot_abstract_machine/exceptions.py:L145-L146`](../../../../../cognitive_robot_abstract_machine/exceptions.py#L145-L146) (2 LOC)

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

### Class `UnorderableOrmInterfacesError`

**Source:** [`cognitive_robot_abstract_machine/exceptions.py:L150-L171`](../../../../../cognitive_robot_abstract_machine/exceptions.py#L150-L171) | **Bases:** `DataclassException` | **Decorators:** `@dataclass` | **Class references:** 2 prod, 2 test

Raised when ORM interfaces build on each other in a cycle, or on an interface their
workspace lacks, so no order builds each after the ones it builds on.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `package_names` | `tuple[str, ...]` | *(required)* | Names of the packages whose interfaces could not be placed in the build order. |

#### `UnorderableOrmInterfacesError.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cognitive_robot_abstract_machine/exceptions.py:L161-L165`](../../../../../cognitive_robot_abstract_machine/exceptions.py#L161-L165) (5 LOC)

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

#### `UnorderableOrmInterfacesError.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`cognitive_robot_abstract_machine/exceptions.py:L167-L171`](../../../../../cognitive_robot_abstract_machine/exceptions.py#L167-L171) (5 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation:** Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Advice on how to fix the error, or an empty string if there is no specific advice.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.exceptions.CanBehaveLikeDataclassException.suggest_correction`
