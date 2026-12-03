[Master Index](../../../README.md) / [Package Guide (`root`)](../../README.md)

# Module `scripts.sync_version`

- **Source:** [`scripts/sync_version.py`](../../../../../scripts/sync_version.py) (517 lines)
- **Package / Subpackage:** `root/scripts`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 8 classes, 1 top-level functions, 26 total functions/methods (26 active, 0 test-only, 0 unreferenced)

## Overview

Workspace-wide release version synchronizer invoked by the `sync-version` pre-commit hook and developer release workflows. It reads the single authoritative version from the root `VERSION` file, discovers the root and all `[tool.uv.workspace]` member packages (`Repository`), generates each package's `_version.py` module, injects `[tool.uv] cache-keys` so `uv` invalidates metadata when version modules change, updates static `[project].version` declarations on parent aggregator packages, and rewrites inter-workspace dependency specifiers in both `dependencies` and `[project.optional-dependencies]` using `==version` for co-released packages (same `release_directory`, e.g., `krrood` sub-distributions) and `>=version` for independently released packages while preserving extras and environment markers; supports `--check` for non-mutating CI/drift verification.

> **Module docstring:** Synchronize the root VERSION file into every package of the workspace: the root and the
members of its `[tool.uv.workspace]`. Dependencies between them require at least that
version, and exactly it between packages released together.

`--check` writes nothing and exits non-zero when a file would change.

## Contents

- **Top-Level Functions:** [`main`](#main)
- **Classes:** [`RepositoryFile`](#class-repositoryfile) (0 methods), [`MetadataFile`](#class-metadatafile) (0 methods), [`CommandFlag`](#class-commandflag) (0 methods), [`VersionOperator`](#class-versionoperator) (0 methods), [`DependencyDeclaration`](#class-dependencydeclaration) (1 methods), [`VersionedPackage`](#class-versionedpackage) (14 methods), [`ManagedFile`](#class-managedfile) (1 methods), [`Repository`](#class-repository) (9 methods)

## Top-Level Functions

### `main`

- **Kind:** `function` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`scripts/sync_version.py:L495-L513`](../../../../../scripts/sync_version.py#L495-L513) (19 LOC)

```python
def main() -> int
```

**Explanation:** CLI entry point for `scripts/sync_version.py`, run automatically by the `sync-version` pre-commit hook and manually/in CI with `--check`. Instantiates `Repository.from_this_checkout()`; when `--check` is passed, prints every outdated file with remediation instructions and returns `1` if any exist (`0` otherwise) without modifying disk; otherwise writes all outdated managed files via `repository.synchronize()`, prints each updated path, and returns `0`.

**Returns:** `int` — The exit status: non-zero when `--check` finds an outdated file.

**Implementation Details:**
- Key calls: `repository.synchronize`, `print`, `parser.parse_args`, `repository.outdated_files`, `int`, `bool`, `Repository.from_this_checkout`, `parser.add_argument`, `argparse.ArgumentParser`, `__doc__.strip().split` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — Invoked from module __main__ block; Repository utility script entry point (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/sync_version.py:517 (<module>)`

## Classes

### Class `RepositoryFile`

**Source:** [`scripts/sync_version.py:L24-L32`](../../../../../scripts/sync_version.py#L24-L32) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

The files this script reads, by name.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MetadataFile`

**Source:** [`scripts/sync_version.py:L35-L54`](../../../../../scripts/sync_version.py#L35-L54) | **Bases:** `StrEnum` | **Class references:** 2 prod, 0 test

The files at the root of a package's directory whose change makes uv rebuild the
package's metadata unless the package declares other cache keys.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CommandFlag`

**Source:** [`scripts/sync_version.py:L57-L62`](../../../../../scripts/sync_version.py#L57-L62) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

The command-line flags of this script.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `VersionOperator`

**Source:** [`scripts/sync_version.py:L65-L78`](../../../../../scripts/sync_version.py#L65-L78) | **Bases:** `StrEnum` | **Class references:** 3 prod, 0 test

How a dependency on another package of the workspace is bounded.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DependencyDeclaration`

**Source:** [`scripts/sync_version.py:L81-L111`](../../../../../scripts/sync_version.py#L81-L111) | **Bases:** `StrEnum` | **Class references:** 2 prod, 0 test

The kinds of dependency a `pyproject.toml` declares, each by the pattern that
finds the part of the file declaring them.

#### `DependencyDeclaration.declared_specifiers`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`scripts/sync_version.py:L100-L111`](../../../../../scripts/sync_version.py#L100-L111) (12 LOC)

```python
def declared_specifiers(self, *, pyproject: Pyproject) -> list[str]
```

**Explanation:** Returns all raw dependency specifier strings belonging to this `DependencyDeclaration` variant from a parsed `Pyproject`. For `DependencyDeclaration.REQUIRED`, returns `pyproject.dependencies`; for `DependencyDeclaration.OPTIONAL`, flattens all lists across `pyproject.optional_dependencies.values()`. Iterated by `VersionedPackage.pyproject_text` when rewriting inter-workspace version bounds.

**Parameters:**
- `pyproject`: `Pyproject` — What this script reads of a `pyproject.toml`.

**Returns:** `list[str]` — The dependencies of this kind it declares, as written.

**Implementation Details:**
- Key calls: `pyproject.optional_dependencies.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `scripts/sync_version.py:245 (VersionedPackage.pyproject_text)`

### Class `VersionedPackage`

**Source:** [`scripts/sync_version.py:L116-L337`](../../../../../scripts/sync_version.py#L116-L337) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 3 prod, 0 test

A package whose version setuptools reads from a module of the package's own, or one
that declares the version of the packages its directory holds.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `directory` | `Path` | *(required)* | The directory the package's `pyproject.toml` is in. |
| `pyproject` | `Pyproject` | *(required)* | What this script reads of that file. |

#### `VersionedPackage.from_directory`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/sync_version.py:L133-L151`](../../../../../scripts/sync_version.py#L133-L151) (19 LOC)

```python
@classmethod
def from_directory(cls, *, directory: Path, holds_other_packages: bool) -> VersionedPackage | None
```

**Explanation:** Classmethod factory that parses a package's `pyproject.toml` via `Pyproject.from_directory` and filters out packages not managed by `sync_version.py`. Returns a `VersionedPackage` only if setuptools dynamically reads its version from a dedicated submodule (`has_version_module`, i.e., dotted module path length >= 2, avoiding `__init__.py` versions) or if it is a parent directory holding nested workspace packages (`holds_other_packages`) with a static `declared_version`.

**Parameters:**
- `directory`: `Path` — A directory holding a `pyproject.toml`.
- `holds_other_packages`: `bool` — Whether another package of the workspace is in the directory.

**Returns:** `VersionedPackage | None` — Its package, or `None` when it reads no version from a module of its own and declares none for packages it holds - a `__version__` set in the package's `__init__` is not this script's to write.

**Implementation Details:**
- Key calls: `cls`, `Pyproject.from_directory`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/sync_version.py:404 (Repository.versioned_packages)`

#### `VersionedPackage.has_version_module`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/sync_version.py:L154-L158`](../../../../../scripts/sync_version.py#L154-L158) (5 LOC)

```python
@property
def has_version_module(self) -> bool
```

**Explanation:** Read-only property returning `len(self.version_module_path) >= 2`.

**Returns:** `bool` — Whether setuptools reads the version from a module of the package.

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Intra-package callers: `scripts/sync_version.py:240 (VersionedPackage.pyproject_text)`

#### `VersionedPackage.distribution_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/sync_version.py:L161-L165`](../../../../../scripts/sync_version.py#L161-L165) (5 LOC)

```python
@property
def distribution_name(self) -> str
```

**Explanation:** Read-only property returning `self.pyproject.distribution_name`.

**Returns:** `str` — The package's name as an installer compares names.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 0)
- Intra-package callers: `scripts/sync_version.py:247 (VersionedPackage.pyproject_text)`

#### `VersionedPackage.version_module_path`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/sync_version.py:L168-L173`](../../../../../scripts/sync_version.py#L168-L173) (6 LOC)

```python
@property
def version_module_path(self) -> list[str]
```

**Explanation:** Read-only property returning `self.pyproject.version_attribute.split('.')[:-1]`.

**Returns:** `list[str]` — The dotted path of the module the version is read from, split, e.g. `["krrood", "_version"]`; empty when the version is not read from one.

**Implementation Details:**
- Key calls: `self.pyproject.version_attribute.split`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/sync_version.py:158 (VersionedPackage.has_version_module)`, `scripts/sync_version.py:182 (VersionedPackage.package_directory)`, `scripts/sync_version.py:197 (VersionedPackage.version_file)`

#### `VersionedPackage.package_directory`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/sync_version.py:L176-L189`](../../../../../scripts/sync_version.py#L176-L189) (14 LOC)

```python
@property
def package_directory(self) -> Path
```

**Explanation:** Resolves the filesystem directory corresponding to the top-level package segment in `self.version_module_path[0]` following setuptools resolution precedence: first explicit `named_package_directories` (`package-dir`), then `default_package_directory` (`""`), then the first `find_search_directories` entry (`[tool.setuptools.packages.find].where`), and finally `<self.directory>/<package_name>`. Used by `version_file` to locate `_version.py` accurately across flat and `src/` layouts.

**Returns:** `Path` — Where setuptools finds the package: the directory `package-dir` maps it to, or the one it maps every package to, or the first `packages.find` directory, or else the package's own name beside its `pyproject.toml`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/sync_version.py:196 (VersionedPackage.version_file)`

#### `VersionedPackage.version_file`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/sync_version.py:L192-L198`](../../../../../scripts/sync_version.py#L192-L198) (7 LOC)

```python
@property
def version_file(self) -> Path
```

**Explanation:** Read-only property returning `self.package_directory.joinpath(*self.version_module_path[1:]).with_suffix('.py')`.

**Returns:** `Path` — The module this package reads its version from.

**Implementation Details:**
- Key calls: `self.package_directory.joinpath(*self.version_module_path[1:]).with_suffix`, `self.package_directory.joinpath`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `scripts/sync_version.py:214 (VersionedPackage.cache_keys)`

#### `VersionedPackage.pyproject_file`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/sync_version.py:L201-L205`](../../../../../scripts/sync_version.py#L201-L205) (5 LOC)

```python
@property
def pyproject_file(self) -> Path
```

**Explanation:** Read-only property returning `self.directory / MetadataFile.PYPROJECT`.

**Returns:** `Path` — The package's `pyproject.toml`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `scripts/sync_version.py:239 (VersionedPackage.pyproject_text)`

#### `VersionedPackage.cache_keys`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/sync_version.py:L208-L214`](../../../../../scripts/sync_version.py#L208-L214) (7 LOC)

```python
@property
def cache_keys(self) -> list[str]
```

**Explanation:** Read-only property returning `[*MetadataFile, self.version_file.relative_to(self.directory).as_posix()]`.

**Returns:** `list[str]` — The files, relative to the package's directory, whose change makes uv rebuild the package's metadata: those of `MetadataFile` and the version module, so uv sees a new version.

**Implementation Details:**
- Key calls: `self.version_file.relative_to(self.directory).as_posix`, `self.version_file.relative_to`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/sync_version.py:270 (VersionedPackage.declare_cache_keys)`

#### `VersionedPackage.version_module_text`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`scripts/sync_version.py:L216-L221`](../../../../../scripts/sync_version.py#L216-L221) (6 LOC)

```python
def version_module_text(self, *, version: str) -> str
```

**Explanation:** Generates the canonical source text (`__version__ = "<version>"\n`) to write into a package's dedicated version module (such as `_version.py`). Called by `Repository.expected_files` for every workspace package whose setuptools dynamic version attribute resolves to a package-owned module.

**Parameters:**
- `version`: `str` — The version the package is to carry.

**Returns:** `str` — The content its version module is to have.

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `scripts/sync_version.py:455 (Repository.expected_files)`

#### `VersionedPackage.pyproject_text`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`scripts/sync_version.py:L223-L262`](../../../../../scripts/sync_version.py#L223-L262) (40 LOC)

```python
def pyproject_text(self, *, siblings: set[str], released_together: set[str], version: str) -> str
```

**Explanation:** Computes the synchronized text of a package's `pyproject.toml` while preserving formatting, comments, extras, and environment markers. If the package uses a dynamic version module, it ensures `[tool.uv] cache-keys` includes `MetadataFile` entries plus the version module via `declare_cache_keys`; if the package declares a static `[project].version`, it updates it via `replace_declared_version`; finally it iterates over all `REQUIRED` and `OPTIONAL` dependency specifiers, canonicalizes each requirement name via `packaging.utils.canonicalize_name`, skips non-sibling or self dependencies, and rewrites sibling bounds in-place using `==version` for `released_together` packages and `>=version` for independently released siblings.

**Parameters:**
- `siblings`: `set[str]` — The names, as an installer compares them, of the packages whose release carries `version`.
- `released_together`: `set[str]` — The names of the siblings released together with this package.
- `version`: `str` — The version every sibling is released at.

**Returns:** `str` — The content of the package's `pyproject.toml` with every required and optional dependency on a sibling bounded to `==version` if it is released together with this package and to `>=version` otherwise, and the declared version, if any, set to `version`. A bound already there is replaced; extras and markers stay, and so does everything else in the file. A package with a version module declares `cache_keys`.

**Implementation Details:**
- Key calls: `declaration.declared_specifiers`, `canonicalize_name`, `Requirement`, `self.replace_dependency`, `self.bounded`, `self.replace_declared_version`, `self.declare_cache_keys`, `self.pyproject_file.read_text`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `scripts/sync_version.py:467 (Repository.expected_files)`

#### `VersionedPackage.declare_cache_keys`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/sync_version.py:L264-L287`](../../../../../scripts/sync_version.py#L264-L287) (24 LOC)

```python
def declare_cache_keys(self, *, text: str) -> str
```

**Explanation:** Idempotently inserts or replaces `cache-keys = [...]` under `[tool.uv]` in `pyproject.toml` text so `uv` invalidates package metadata whenever `pyproject.toml`, `setup.py`, `setup.cfg`, or the package's `_version.py` changes. Replaces an existing `cache-keys = [...]` array in place if present; otherwise inserts immediately under an existing `[tool.uv]` header, before the first `[tool.uv.*]` subtable, or appends a new `[tool.uv]` section at the end of the file.

**Parameters:**
- `text`: `str` — The content of the package's `pyproject.toml`.

**Returns:** `str` — `text` whose `[tool.uv]` table declares `cache_keys` instead of any cache keys declared before; the table is added if it is missing.

**Implementation Details:**
- Key calls: `text.rstrip`, `subtable.start`, `re.search`, `re.escape`, `header.end`, `declared.search`, `declared.sub`, `re.compile`, `''.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/sync_version.py:241 (VersionedPackage.pyproject_text)`

#### `VersionedPackage.replace_declared_version`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/sync_version.py:L290-L303`](../../../../../scripts/sync_version.py#L290-L303) (14 LOC)

```python
@staticmethod
def replace_declared_version(*, text: str, version: str) -> str
```

**Explanation:** Replaces the first top-level `version = "..."` (or single-quoted) line in `pyproject.toml` text with `version`, preserving original whitespace and quote style via a multiline regex substitution. Used by `pyproject_text` for parent/aggregator workspace packages that carry a static `[project].version`.

**Parameters:**
- `text`: `str` — The content of a `pyproject.toml` whose `[project]` table states a version.
- `version`: `str` — The version to state instead.

**Returns:** `str` — `text` with that version replaced.

**Implementation Details:**
- Key calls: `re.sub`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/sync_version.py:243 (VersionedPackage.pyproject_text)`

#### `VersionedPackage.bounded`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/sync_version.py:L306-L319`](../../../../../scripts/sync_version.py#L306-L319) (14 LOC)

```python
@staticmethod
def bounded(*, specifier: str, operator: VersionOperator, version: str) -> str
```

**Explanation:** Rewrites a PEP 508 dependency specifier string by replacing its version constraint with `<operator><version>` while preserving sorted extras (`[extra1,extra2]`) and any raw trailing environment marker slice starting at `;`. Parses the requirement with `packaging.requirements.Requirement` and is invoked by `pyproject_text` for every inter-workspace dependency.

**Parameters:**
- `specifier`: `str` — A dependency as the `dependencies` array lists it.
- `operator`: `VersionOperator` — How the dependency is bounded by `version`.
- `version`: `str` — The version that bounds it.

**Returns:** `str` — The dependency with its version specifier replaced by `operator` and `version`; its extras and its environment marker, written as they were, stay.

**Implementation Details:**
- Key calls: `specifier.index`, `','.join`, `sorted`, `Requirement`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/sync_version.py:258 (VersionedPackage.pyproject_text)`

#### `VersionedPackage.replace_dependency`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/sync_version.py:L322-L337`](../../../../../scripts/sync_version.py#L322-L337) (16 LOC)

```python
@staticmethod
def replace_dependency(*, text: str, declaration: DependencyDeclaration, old: str, new: str) -> str
```

**Explanation:** Scoped regex replacer that locates either the `[project]` `dependencies = [...]` array or the `[project.optional-dependencies]` table matched by `declaration` and replaces every quoted occurrence of `old` with `new` inside that section only. Preserves comments, formatting, quote style, and unrelated tables such as `[dependency-groups]`.

**Parameters:**
- `text`: `str` — The content of a `pyproject.toml`.
- `declaration`: `DependencyDeclaration` — The kind of dependency `old` is.
- `old`: `str` — A dependency as the file declares it.
- `new`: `str` — What to declare instead.

**Returns:** `str` — `text` with every `old` entry of the part declaring `declaration` replaced by `new`; nothing else, such as a dependency group naming the same package, is touched.

**Implementation Details:**
- Key calls: `part.start`, `part.end`, `entry.sub`, `re.compile`, `re.escape`, `re.search`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/sync_version.py:254 (VersionedPackage.pyproject_text)`

### Class `ManagedFile`

**Source:** [`scripts/sync_version.py:L342-L362`](../../../../../scripts/sync_version.py#L342-L362) | **Decorators:** `@dataclass(frozen=True)` | **Class references:** 5 prod, 0 test

A file this script keeps in sync, with the content it is to have.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `path` | `Path` | *(required)* | Where the file is. |
| `text` | `str` | *(required)* | The content the file is to have. |

#### `ManagedFile.is_outdated`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`scripts/sync_version.py:L358-L362`](../../../../../scripts/sync_version.py#L358-L362) (5 LOC)

```python
@property
def is_outdated(self) -> bool
```

**Explanation:** Property that checks whether a managed target file (`_version.py` or `pyproject.toml`) requires updating by verifying either that `self.path` does not yet exist on disk or that its current file contents differ from the expected `self.text`. Used by `Repository.outdated_files` for both `--check` validation and minimal-write synchronization.

**Returns:** `bool` — Whether the file is missing or its content differs from `text`.

**Implementation Details:**
- Key calls: `self.path.exists`, `self.path.read_text`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `scripts/sync_version.py:480 (Repository.outdated_files)`

### Class `Repository`

**Source:** [`scripts/sync_version.py:L366-L491`](../../../../../scripts/sync_version.py#L366-L491) | **Decorators:** `@dataclass(frozen=True, kw_only=True)` | **Class references:** 1 prod, 0 test

This repository, whose root holds the version every package carries.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `root` | `Path` | *(required)* | The repository's root directory. |

#### `Repository.from_this_checkout`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/sync_version.py:L377-L381`](../../../../../scripts/sync_version.py#L377-L381) (5 LOC)

```python
@classmethod
def from_this_checkout(cls) -> Repository
```

**Explanation:** Implementation defined in source.

**Returns:** `Repository` — The repository this script is checked out in.

**Implementation Details:**
- Key calls: `cls`, `Path(__file__).resolve`, `Path`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/sync_version.py:505 (main)`

#### `Repository.version`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/sync_version.py:L384-L388`](../../../../../scripts/sync_version.py#L384-L388) (5 LOC)

```python
@property
def version(self) -> str
```

**Explanation:** Read-only property returning `(self.root / RepositoryFile.VERSION).read_text().strip()`.

**Returns:** `str` — The version every package is to carry.

**Implementation Details:**
- Key calls: `(self.root / RepositoryFile.VERSION).read_text().strip`, `(self.root / RepositoryFile.VERSION).read_text`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/sync_version.py:470 (Repository.expected_files)`, `scripts/sync_version.py:455 (Repository.expected_files)`

#### `Repository.package_directories`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/sync_version.py:L391-L396`](../../../../../scripts/sync_version.py#L391-L396) (6 LOC)

```python
@property
def package_directories(self) -> list[Path]
```

**Explanation:** Read-only property returning `[self.root] + sorted((self.root / member for member in members))`.

**Returns:** `list[Path]` — The root and every member of the root's `[tool.uv.workspace]`.

**Implementation Details:**
- Key calls: `sorted`, `Pyproject.from_directory`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/sync_version.py:408 (Repository.versioned_packages)`, `scripts/sync_version.py:422 (Repository.packages_held_by)`, `scripts/sync_version.py:435 (Repository.release_directory)`

#### `Repository.versioned_packages`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/sync_version.py:L398-L410`](../../../../../scripts/sync_version.py#L398-L410) (13 LOC)

```python
def versioned_packages(self) -> list[VersionedPackage]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[VersionedPackage]` — The packages among the root and the workspace members that read their version from a module of their own or declare it for packages they hold.

**Implementation Details:**
- Key calls: `VersionedPackage.from_directory`, `bool`, `self.packages_held_by`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/sync_version.py:447 (Repository.expected_files)`

#### `Repository.packages_held_by`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/sync_version.py:L412-L424`](../../../../../scripts/sync_version.py#L412-L424) (13 LOC)

```python
def packages_held_by(self, *, directory: Path) -> list[Path]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `directory`: `Path` — A package directory.

**Returns:** `list[Path]` — The other package directories inside it; none for the root, whose members are released on their own.

**Implementation Details:**
- Key calls: `other.is_relative_to`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/sync_version.py:406 (Repository.versioned_packages)`

#### `Repository.release_directory`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/sync_version.py:L426-L441`](../../../../../scripts/sync_version.py#L426-L441) (16 LOC)

```python
def release_directory(self, *, package: VersionedPackage) -> Path
```

**Explanation:** Determines the release-group root for a `VersionedPackage` by finding the shallowest (outermost) non-root workspace member directory that contains or equals `package.directory`, defaulting to `self.root` if none matches. Packages sharing the same `release_directory` (e.g., all `krrood/*` sub-distributions under `krrood/`) are treated as `released_together` and pinned to each other with `==version`, whereas top-level packages are bounded with `>=version`.

**Parameters:**
- `package`: `VersionedPackage` — A package of the workspace.

**Returns:** `Path` — The outermost package directory, the root aside, that holds the package or is its own; packages with the same one are released together.

**Implementation Details:**
- Key calls: `min`, `package.directory.is_relative_to`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/sync_version.py:462 (Repository.expected_files)`, `scripts/sync_version.py:461 (Repository.expected_files)`

#### `Repository.expected_files`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/sync_version.py:L443-L474`](../../../../../scripts/sync_version.py#L443-L474) (32 LOC)

```python
def expected_files(self) -> list[ManagedFile]
```

**Explanation:** Builds the complete list of `ManagedFile` targets across the repository root and all `[tool.uv.workspace]` member packages for the version in root `VERSION`. Resolves all `versioned_packages()`, collects the `siblings` distribution-name set, emits a `ManagedFile` for each package's `_version.py` (when `has_version_module` is true), computes the `released_together` group of packages sharing the same outermost `release_directory` (so nested distributions like `krrood/*` pin each other with `==version` while separate top-level packages pin with `>=version`), and emits each package's rewritten `pyproject.toml`.

**Returns:** `list[ManagedFile]` — Every file this script manages, with the content it is to have.

**Implementation Details:**
- Key calls: `files.append`, `ManagedFile`, `package.version_module_text`, `self.release_directory`, `package.pyproject_text`, `self.versioned_packages`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/sync_version.py:480 (Repository.outdated_files)`

#### `Repository.outdated_files`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/sync_version.py:L476-L480`](../../../../../scripts/sync_version.py#L476-L480) (5 LOC)

```python
def outdated_files(self) -> list[ManagedFile]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[ManagedFile]` — The managed files whose content differs from what they are to have.

**Implementation Details:**
- Key calls: `self.expected_files`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/sync_version.py:488 (Repository.synchronize)`, `scripts/sync_version.py:507 (main)`

#### `Repository.synchronize`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`scripts/sync_version.py:L482-L491`](../../../../../scripts/sync_version.py#L482-L491) (10 LOC)

```python
def synchronize(self) -> list[ManagedFile]
```

**Explanation:** Write every managed file whose content is outdated.

**Returns:** `list[ManagedFile]` — The files written.

**Implementation Details:**
- Key calls: `file.path.write_text`, `self.outdated_files`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within root (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `scripts/sync_version.py:511 (main)`
