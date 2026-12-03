[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../README.md)

# Module `krrood.development_tools.pyproject`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/pyproject.py`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/pyproject.py) (134 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 2 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Defines `PyprojectKey` and frozen dataclass `Pyproject`, parsing distribution name (canonicalized via `packaging.utils`), declared/dynamic version, dependencies, optional dependencies, setuptools package directories, and `[tool.uv.workspace].members` from `pyproject.toml`. Used by `continuous_integration_jobs.py` and workspace release/check scripts.

> **Module docstring:** The parts of a `pyproject.toml` the development tools read.

## Contents

- **Classes:** [`PyprojectKey`](#class-pyprojectkey) (0 methods), [`Pyproject`](#class-pyproject) (3 methods)

## Classes

### Class `PyprojectKey`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/pyproject.py:L18-L42`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/pyproject.py#L18-L42) | **Bases:** `StrEnum` | **Class references:** 24 prod, 0 test

The keys of a `pyproject.toml` the development tools read.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `Pyproject`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/pyproject.py:L47-L134`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/pyproject.py#L47-L134) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 8 prod, 2 test

The parts of a `pyproject.toml` the development tools read.

Only `from_text` knows where in the file they are.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `distribution_name` | `str` | *(required)* | The `[project]` name as an installer compares names. |
| `declared_version` | `str \| None` | *(required)* | The version the `[project]` table states; `None` when it states none. |
| `dependencies` | `list[str]` | *(required)* | The `[project]` dependencies as written. |
| `optional_dependencies` | `dict[str, list[str]]` | *(required)* | The `[project.optional-dependencies]` as written, by extra; empty without any. |
| `version_attribute` | `str` | *(required)* | The dotted path of the attribute setuptools reads the version from; empty when it reads it from elsewhere. |
| `named_package_directories` | `dict[str, str]` | *(required)* | The directory setuptools finds each package in, where `package-dir` names the package. |
| `default_package_directory` | `str \| None` | *(required)* | The directory setuptools finds every package not named in `named_package_directories` in; `None` without one. |
| `find_search_directories` | `list[str] \| None` | *(required)* | The directories setuptools searches for packages; `None` when it does not search. |
| `workspace_members` | `list[str]` | *(required)* | The `[tool.uv.workspace]` members; empty without a workspace. |

#### `Pyproject.file_name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/pyproject.py:L86-L90`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/pyproject.py#L86-L90) (5 LOC)

```python
@classproperty
def file_name(cls) -> str
```

**Explanation:** The name of the file that declares a Python project.

**Returns:** `str` — Returns `'pyproject.toml'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/pyproject.py:134 (Pyproject.from_directory)`
- Test references: `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:291 (test_change_outside_every_member_affects_all_tests)`

#### `Pyproject.from_text`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/pyproject.py:L93-L126`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/pyproject.py#L93-L126) (34 LOC)

```python
@classmethod
def from_text(cls, *, text: str) -> Pyproject
```

**Explanation:** Parses raw `pyproject.toml` text with `tomllib.loads` into a frozen `Pyproject` model, extracting canonicalized `[project].name`, declared version or setuptools dynamic `attr`, dependencies, optional dependencies, setuptools `package-dir` mappings (splitting out the `""` default root), `packages.find.where` directories, and `[tool.uv.workspace].members`.

**Parameters:**
- `text`: `str` — The content of a `pyproject.toml`.

**Returns:** `Pyproject` — What the tools read of it.

**Implementation Details:**
- Key calls: `cls`, `canonicalize_name`, `project.get`, `setuptools.get(PyprojectKey.DYNAMIC, {}).get(PyprojectKey.VERSION, {}).get`, `setuptools.get(PyprojectKey.DYNAMIC, {}).get`, `setuptools.get`, `tool.get(PyprojectKey.UV, {}).get(PyprojectKey.WORKSPACE, {}).get`, `tool.get(PyprojectKey.UV, {}).get`, `tool.get`, `isinstance` (+6 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/pyproject.py:134 (Pyproject.from_directory)`

#### `Pyproject.from_directory`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/pyproject.py:L129-L134`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/pyproject.py#L129-L134) (6 LOC)

```python
@classmethod
def from_directory(cls, *, directory: Path) -> Pyproject
```

**Explanation:** Reads `directory / "pyproject.toml"` and parses it via `cls.from_text(...)`. Used across `continuous_integration_jobs.py` and workspace tooling scripts to inspect member package metadata.

**Parameters:**
- `directory`: `Path` — A directory holding a `pyproject.toml`.

**Returns:** `Pyproject` — What the tools read of that file.

**Implementation Details:**
- Key calls: `cls.from_text`, `(directory / Pyproject.file_name).read_text`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 2, dynamic: 0, tests: 0)
- Cross-package callers: `scripts/sync_version.py:145 (VersionedPackage.from_directory)`, `scripts/sync_version.py:395 (Repository.package_directories)`
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:166 (WorkspaceMember.from_directory)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:259 (Workspace.from_repository_root)`
