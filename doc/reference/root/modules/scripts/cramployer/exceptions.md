[Master Index](../../../../README.md) / [Package Guide (`root`)](../../../README.md)

# Module `scripts.cramployer.exceptions`

- **Source:** [`scripts/cramployer/exceptions.py`](../../../../../../scripts/cramployer/exceptions.py) (154 lines)
- **Package / Subpackage:** `root/scripts`
- **Definitions:** 8 classes, 0 top-level functions, 15 total functions/methods (15 active, 0 test-only, 0 unreferenced)

## Overview

Standalone exception hierarchy for Cramployer installation and host-launcher failures. Deliberately subclasses `ValueError` (implementing `error_message` and `suggest_correction`) rather than `krrood.exceptions.DataclassException`, because `scripts/cramployer/installation.py` runs inside a fresh Docker image before `krrood` or any workspace dependency is installed; defines `InstallationError`, `UnsupportedPackages`, `UnknownWorkspacePackage`, `UnknownWorkspaceExtra`, `InvalidDependencySource`, `DesktopAuthorizationFailure`, `DesktopUnavailable`, and `SourceCopyFailed`.

> **Module docstring:** Installation failures available before workspace dependencies are installed.

These exceptions deliberately inherit from `ValueError` rather than
`krrood.exceptions.DataclassException`: the installer must validate a fresh image
before installing krrood or any other workspace package.

## Contents

- **Classes:** [`InstallationError`](#class-installationerror) (3 methods), [`UnsupportedPackages`](#class-unsupportedpackages) (2 methods), [`UnknownWorkspacePackage`](#class-unknownworkspacepackage) (2 methods), [`UnknownWorkspaceExtra`](#class-unknownworkspaceextra) (2 methods), [`InvalidDependencySource`](#class-invaliddependencysource) (2 methods), [`DesktopAuthorizationFailure`](#class-desktopauthorizationfailure) (0 methods), [`DesktopUnavailable`](#class-desktopunavailable) (2 methods), [`SourceCopyFailed`](#class-sourcecopyfailed) (2 methods)

## Classes

### Class `InstallationError`

**Source:** [`scripts/cramployer/exceptions.py:L19-L38`](../../../../../../scripts/cramployer/exceptions.py#L19-L38) | **Bases:** `ValueError`, `ABC` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 6 prod, 0 test

An invalid installation selection with corrective advice.

#### `InstallationError.error_message`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/cramployer/exceptions.py:L25-L28`](../../../../../../scripts/cramployer/exceptions.py#L25-L28) (4 LOC)

```python
@abstractmethod
def error_message(self) -> str
```

**Explanation:** Describe the invalid installation state.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `scripts.cramployer.exceptions.UnsupportedPackages.error_message`, `scripts.cramployer.exceptions.UnknownWorkspacePackage.error_message`, `scripts.cramployer.exceptions.UnknownWorkspaceExtra.error_message`, `scripts.cramployer.exceptions.InvalidDependencySource.error_message`, `scripts.cramployer.exceptions.DesktopUnavailable.error_message`, `scripts.cramployer.exceptions.SourceCopyFailed.error_message`
- Intra-package callers: `scripts/cramployer/exceptions.py:38 (InstallationError.__str__)`

#### `InstallationError.suggest_correction`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/cramployer/exceptions.py:L31-L34`](../../../../../../scripts/cramployer/exceptions.py#L31-L34) (4 LOC)

```python
@abstractmethod
def suggest_correction(self) -> str
```

**Explanation:** Explain how to make the installation valid.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `scripts.cramployer.exceptions.UnsupportedPackages.suggest_correction`, `scripts.cramployer.exceptions.UnknownWorkspacePackage.suggest_correction`, `scripts.cramployer.exceptions.UnknownWorkspaceExtra.suggest_correction`, `scripts.cramployer.exceptions.InvalidDependencySource.suggest_correction`, `scripts.cramployer.exceptions.DesktopUnavailable.suggest_correction`, `scripts.cramployer.exceptions.SourceCopyFailed.suggest_correction`
- Intra-package callers: `scripts/cramployer/exceptions.py:38 (InstallationError.__str__)`

#### `InstallationError.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`scripts/cramployer/exceptions.py:L36-L38`](../../../../../../scripts/cramployer/exceptions.py#L36-L38) (3 LOC)

```python
def __str__(self) -> str
```

**Explanation:** Present the failure and its corrective action together.

**Returns:** `str` — Returns `f'{self.error_message()}\n{self.suggest_correction()}'`.

**Implementation Details:**
- Key calls: `self.error_message`, `self.suggest_correction`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `UnsupportedPackages`

**Source:** [`scripts/cramployer/exceptions.py:L42-L56`](../../../../../../scripts/cramployer/exceptions.py#L42-L56) | **Bases:** `InstallationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Optional package selections unsupported by the shared installer.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `packages` | `tuple[str, ...]` | *(required)* | Unsupported package selections. |

#### `UnsupportedPackages.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`scripts/cramployer/exceptions.py:L50-L51`](../../../../../../scripts/cramployer/exceptions.py#L50-L51) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation (Inherited from `scripts.cramployer.exceptions.InstallationError.error_message`):** Describe the invalid installation state.

Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — Returns `f"Unsupported optional packages: {', '.join(self.packages)}."`.

**Implementation Details:**
- Key calls: `', '.join`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (scripts.cramployer.exceptions.InstallationError.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `scripts.cramployer.exceptions.InstallationError.error_message`

#### `UnsupportedPackages.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`scripts/cramployer/exceptions.py:L53-L56`](../../../../../../scripts/cramployer/exceptions.py#L53-L56) (4 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation (Inherited from `scripts.cramployer.exceptions.InstallationError.suggest_correction`):** Explain how to make the installation valid.

Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Returns `"Select optional packages listed in cramployer's dependency documentation."`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (scripts.cramployer.exceptions.InstallationError.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `scripts.cramployer.exceptions.InstallationError.suggest_correction`

### Class `UnknownWorkspacePackage`

**Source:** [`scripts/cramployer/exceptions.py:L60-L74`](../../../../../../scripts/cramployer/exceptions.py#L60-L74) | **Bases:** `InstallationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

An extra selection does not identify a workspace member.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `selection` | `str` | *(required)* | Requested package and extra. |

#### `UnknownWorkspacePackage.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`scripts/cramployer/exceptions.py:L68-L69`](../../../../../../scripts/cramployer/exceptions.py#L68-L69) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation (Inherited from `scripts.cramployer.exceptions.InstallationError.error_message`):** Describe the invalid installation state.

Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — Returns `f'Unknown workspace package in extra selection: {self.selection!r}.'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (scripts.cramployer.exceptions.InstallationError.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `scripts.cramployer.exceptions.InstallationError.error_message`

#### `UnknownWorkspacePackage.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`scripts/cramployer/exceptions.py:L71-L74`](../../../../../../scripts/cramployer/exceptions.py#L71-L74) (4 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation (Inherited from `scripts.cramployer.exceptions.InstallationError.suggest_correction`):** Explain how to make the installation valid.

Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Returns `'Use package:extra with a package declared in the root workspace metadata.'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (scripts.cramployer.exceptions.InstallationError.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `scripts.cramployer.exceptions.InstallationError.suggest_correction`

### Class `UnknownWorkspaceExtra`

**Source:** [`scripts/cramployer/exceptions.py:L78-L90`](../../../../../../scripts/cramployer/exceptions.py#L78-L90) | **Bases:** `InstallationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

A workspace member does not declare the requested extra.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `selection` | `str` | *(required)* | Requested package and extra. |

#### `UnknownWorkspaceExtra.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`scripts/cramployer/exceptions.py:L86-L87`](../../../../../../scripts/cramployer/exceptions.py#L86-L87) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation (Inherited from `scripts.cramployer.exceptions.InstallationError.error_message`):** Describe the invalid installation state.

Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — Returns `f'Unknown workspace extra: {self.selection!r}.'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (scripts.cramployer.exceptions.InstallationError.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `scripts.cramployer.exceptions.InstallationError.error_message`

#### `UnknownWorkspaceExtra.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`scripts/cramployer/exceptions.py:L89-L90`](../../../../../../scripts/cramployer/exceptions.py#L89-L90) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation (Inherited from `scripts.cramployer.exceptions.InstallationError.suggest_correction`):** Explain how to make the installation valid.

Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Returns `"Select an extra declared in the package's optional dependencies."`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (scripts.cramployer.exceptions.InstallationError.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `scripts.cramployer.exceptions.InstallationError.suggest_correction`

### Class `InvalidDependencySource`

**Source:** [`scripts/cramployer/exceptions.py:L94-L106`](../../../../../../scripts/cramployer/exceptions.py#L94-L106) | **Bases:** `InstallationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

The requested PyTorch dependency source is unsupported.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `selection` | `str` | *(required)* | Requested dependency mode. |

#### `InvalidDependencySource.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`scripts/cramployer/exceptions.py:L102-L103`](../../../../../../scripts/cramployer/exceptions.py#L102-L103) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation (Inherited from `scripts.cramployer.exceptions.InstallationError.error_message`):** Describe the invalid installation state.

Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — Returns `f'Unsupported PyTorch dependency mode: {self.selection!r}.'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (scripts.cramployer.exceptions.InstallationError.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `scripts.cramployer.exceptions.InstallationError.error_message`

#### `InvalidDependencySource.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`scripts/cramployer/exceptions.py:L105-L106`](../../../../../../scripts/cramployer/exceptions.py#L105-L106) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation (Inherited from `scripts.cramployer.exceptions.InstallationError.suggest_correction`):** Explain how to make the installation valid.

Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Returns `'Set TORCH_MODE to default or cpu.'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (scripts.cramployer.exceptions.InstallationError.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `scripts.cramployer.exceptions.InstallationError.suggest_correction`

### Class `DesktopAuthorizationFailure`

**Source:** [`scripts/cramployer/exceptions.py:L110-L118`](../../../../../../scripts/cramployer/exceptions.py#L110-L118) | **Bases:** `StrEnum` | **Class references:** 4 prod, 0 test

Reasons a host cannot forward desktop authorization.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DesktopUnavailable`

**Source:** [`scripts/cramployer/exceptions.py:L122-L134`](../../../../../../scripts/cramployer/exceptions.py#L122-L134) | **Bases:** `InstallationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 3 test

Desktop authorization cannot be supplied to a graphical container.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `reason` | `DesktopAuthorizationFailure` | *(required)* | Host resource preventing desktop authorization. |

#### `DesktopUnavailable.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`scripts/cramployer/exceptions.py:L130-L131`](../../../../../../scripts/cramployer/exceptions.py#L130-L131) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation (Inherited from `scripts.cramployer.exceptions.InstallationError.error_message`):** Describe the invalid installation state.

Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — Returns `self.reason`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (scripts.cramployer.exceptions.InstallationError.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `scripts.cramployer.exceptions.InstallationError.error_message`

#### `DesktopUnavailable.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`scripts/cramployer/exceptions.py:L133-L134`](../../../../../../scripts/cramployer/exceptions.py#L133-L134) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation (Inherited from `scripts.cramployer.exceptions.InstallationError.suggest_correction`):** Explain how to make the installation valid.

Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Returns `'Use a desktop session with an X11 cookie, or disable GUI access.'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (scripts.cramployer.exceptions.InstallationError.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `scripts.cramployer.exceptions.InstallationError.suggest_correction`

### Class `SourceCopyFailed`

**Source:** [`scripts/cramployer/exceptions.py:L138-L154`](../../../../../../scripts/cramployer/exceptions.py#L138-L154) | **Bases:** `InstallationError` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

ROS source extraction from the base image failed.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `container_name` | `str` | *(required)* | Container providing the source archive. |
| `exit_status` | `int` | *(required)* | Failure status returned by the source-copy process. |

#### `SourceCopyFailed.error_message`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`scripts/cramployer/exceptions.py:L150-L151`](../../../../../../scripts/cramployer/exceptions.py#L150-L151) (2 LOC)

```python
def error_message(self) -> str
```

**Explanation (Inherited from `scripts.cramployer.exceptions.InstallationError.error_message`):** Describe the invalid installation state.

Formats and returns the human-readable error message for this `DataclassException` using its dataclass fields.

**Returns:** `str` — Returns `f'Copying sources from {self.container_name} failed with status {self.exit_status}.'`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (scripts.cramployer.exceptions.InstallationError.error_message) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `scripts.cramployer.exceptions.InstallationError.error_message`

#### `SourceCopyFailed.suggest_correction`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`scripts/cramployer/exceptions.py:L153-L154`](../../../../../../scripts/cramployer/exceptions.py#L153-L154) (2 LOC)

```python
def suggest_correction(self) -> str
```

**Explanation (Inherited from `scripts.cramployer.exceptions.InstallationError.suggest_correction`):** Explain how to make the installation valid.

Returns an actionable correction hint for resolving this exception.

**Returns:** `str` — Returns `"Check Docker access and the base image's ROS source directory."`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (scripts.cramployer.exceptions.InstallationError.suggest_correction) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `scripts.cramployer.exceptions.InstallationError.suggest_correction`
