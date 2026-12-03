[Master Index](../../../../README.md) / [Package Guide (`root`)](../../../README.md)

# Module `scripts.cramployer.workspace`

- **Source:** [`scripts/cramployer/workspace.py`](../../../../../../scripts/cramployer/workspace.py) (116 lines)
- **Package / Subpackage:** `root/scripts`
- **Definitions:** 3 classes, 0 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Zero-dependency TOML metadata parser and validator for optional workspace extras installed during Cramployer image builds. `Workspace.from_json` reads `[tool.uv.workspace].members` from the root `pyproject.toml`, `Package.from_json` reads a member's `[project.optional-dependencies]`, and `WorkspaceFeature.from_selection` validates `package:extra` strings (raising `UnknownWorkspacePackage` or `UnknownWorkspaceExtra`) before `build_commands` emits a shell-quoted `uv sync --active --inexact --package <pkg> --extra <extra>` command.

> **Module docstring:** Optional dependency selections parsed from workspace project metadata.

## Contents

- **Classes:** [`Workspace`](#class-workspace) (1 methods), [`Package`](#class-package) (1 methods), [`WorkspaceFeature`](#class-workspacefeature) (2 methods)

## Classes

### Class `Workspace`

**Source:** [`scripts/cramployer/workspace.py:L24-L43`](../../../../../../scripts/cramployer/workspace.py#L24-L43) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Package directories declared by the workspace manager.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `members` | `list[str]` | *(required)* | Directories containing workspace members. |

#### `Workspace.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/cramployer/workspace.py:L35-L43`](../../../../../../scripts/cramployer/workspace.py#L35-L43) (9 LOC)

```python
@classmethod
def from_json(class_type, *, payload: dict[str, Any]) -> Self
```

**Explanation:** Parse workspace members from root project metadata.

**Parameters:**
- `class_type`
- `payload`: `dict[str, Any]`

**Returns:** `Self` — Returns `class_type(members=payload[PayloadKey.TOOL][PayloadKey.UV][PayloadKey.WORKSPACE][PayloadKey.MEMBERS])`.

**Implementation Details:**
- Key calls: `class_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/cramployer/installation.py:120 (Installation.build_commands)`

### Class `Package`

**Source:** [`scripts/cramployer/workspace.py:L47-L64`](../../../../../../scripts/cramployer/workspace.py#L47-L64) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

Optional dependencies declared by a workspace member.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `extras` | `dict[str, list[str]]` | *(required)* | Declared optional dependency groups. |

#### `Package.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/cramployer/workspace.py:L58-L64`](../../../../../../scripts/cramployer/workspace.py#L58-L64) (7 LOC)

```python
@classmethod
def from_json(class_type, *, payload: dict[str, Any]) -> Self
```

**Explanation:** Parse a member's optional dependencies from project metadata.

**Parameters:**
- `class_type`
- `payload`: `dict[str, Any]`

**Returns:** `Self` — Returns `class_type(extras=payload[PayloadKey.PROJECT].get(PayloadKey.OPTIONAL_DEPENDENCIES, {}))`.

**Implementation Details:**
- Key calls: `class_type`, `payload[PayloadKey.PROJECT].get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/cramployer/workspace.py:94 (WorkspaceFeature.from_selection)`

### Class `WorkspaceFeature`

**Source:** [`scripts/cramployer/workspace.py:L69-L116`](../../../../../../scripts/cramployer/workspace.py#L69-L116) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A validated optional dependency group of a workspace member.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `package` | `str` | *(required)* | Workspace member providing the dependency group. |
| `extra` | `str` | *(required)* | Declared optional dependency group. |

#### `WorkspaceFeature.from_selection`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/cramployer/workspace.py:L85-L99`](../../../../../../scripts/cramployer/workspace.py#L85-L99) (15 LOC)

```python
@classmethod
def from_selection(class_type, *, selection: str, repository: Path, workspace: Workspace) -> Self
```

**Explanation:** Parses and validates a `<package>:<extra>` selection string against the checkout's uv workspace and member metadata. Splits on `":"`, verifies that the separator is present and `package` is listed in `workspace.members` (raising `UnknownWorkspacePackage`), parses `<repository>/<package>/pyproject.toml` via `tomllib` and `Package.from_json`, verifies `extra` exists in `[project.optional-dependencies]` (raising `UnknownWorkspaceExtra`), and returns a validated `WorkspaceFeature`.

**Contract (Docstring):** Validate a package:extra selection against checkout metadata.

**Parameters:**
- `class_type`
- `selection`: `str`
- `repository`: `Path`
- `workspace`: `Workspace`

**Returns:** `Self`

**Implementation Details:**
- Key calls: `class_type`, `UnknownWorkspaceExtra`, `Package.from_json`, `tomllib.loads`, `(repository / package / FileName.PROJECT).read_text`, `UnknownWorkspacePackage`, `selection.partition`
- Raises: `UnknownWorkspaceExtra`; `UnknownWorkspacePackage`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/cramployer/installation.py:124 (Installation.build_commands)`

#### `WorkspaceFeature.build_commands`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`scripts/cramployer/workspace.py:L101-L116`](../../../../../../scripts/cramployer/workspace.py#L101-L116) (16 LOC)

```python
def build_commands(self) -> str
```

**Explanation:** Formats the shell-quoted `uv` invocation (`uv sync --active --inexact --package <self.package> --extra <self.extra>`) that installs a validated optional dependency group into the active Docker virtual environment without uninstalling previously installed packages. Called by `Installation.build_commands` for every requested `WORKSPACE_EXTRAS` entry.

**Contract (Docstring):** Build the command that installs the extra while preserving installed packages.

**Returns:** `str`

**Implementation Details:**
- Key calls: `shlex.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `scripts/cramployer/installation.py:129 (Installation.build_commands)`
