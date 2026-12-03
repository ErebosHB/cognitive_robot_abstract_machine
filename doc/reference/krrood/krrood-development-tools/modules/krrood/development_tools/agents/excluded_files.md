[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../../README.md)

# Module `krrood.development_tools.agents.excluded_files`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/excluded_files.py`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/excluded_files.py) (71 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Provides `ExcludedFiles`, which parses `[tool.krrood.check].exclude` regex patterns from a repository's root `pyproject.toml` and evaluates `excludes(path=...)` against repository-relative POSIX paths so `krrood check` skips generated or opted-out files.

> **Module docstring:** The files a repository keeps out of `krrood check`.

## Contents

- **Classes:** [`ExcludedFiles`](#class-excludedfiles) (2 methods)

## Classes

### Class `ExcludedFiles`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/excluded_files.py:L21-L71`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/excluded_files.py#L21-L71) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 0 test

The files left unchecked, as `[tool.krrood.check]` of the `pyproject.toml` at a
repository's root declares them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `repository_root` | `Path` | *(required)* | The directory holding the repository's `pyproject.toml`. |
| `patterns` | `tuple[str, ...]` | *(required)* | Regular expressions, each searched for in a file's path relative to `repository_root`, written with forward slashes. |

#### `ExcludedFiles.from_repository`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/excluded_files.py:L39-L56`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/excluded_files.py#L39-L56) (18 LOC)

```python
@classmethod
def from_repository(cls, *, repository_root: Path) -> ExcludedFiles
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `repository_root`: `Path` — The repository's root directory.

**Returns:** `ExcludedFiles` — The files it excludes; none when it declares no exclusions.

**Implementation Details:**
- Key calls: `cls`, `tuple`, `check.get`, `pyproject.get(PyprojectKey.TOOL, {}).get(PyprojectKey.KRROOD, {}).get`, `pyproject.get(PyprojectKey.TOOL, {}).get`, `pyproject.get`, `tomllib.loads`, `pyproject_path.read_text`, `pyproject_path.is_file`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:328 (CommandLine.check_files)`

#### `ExcludedFiles.excludes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/excluded_files.py:L58-L71`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/excluded_files.py#L58-L71) (14 LOC)

```python
def excludes(self, *, path: Path) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `path`: `Path` — A file.

**Returns:** `bool` — Whether one of `patterns` matches it; never for a file outside the repository.

**Implementation Details:**
- Key calls: `any`, `re.search`, `relative_path.as_posix`, `absolute_path.relative_to`, `absolute_path.is_relative_to`, `self.repository_root.resolve`, `path.resolve`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:331 (CommandLine.check_files)`
