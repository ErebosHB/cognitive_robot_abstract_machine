[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../README.md)

# Module `krrood.development_tools.continuous_integration_jobs`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py) (881 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 14 classes, 0 top-level functions, 30 total functions/methods (29 active, 1 test-only, 0 unreferenced)

## Overview

Computes affected CI test jobs and GitHub Actions matrices from git diffs across uv workspaces (`Workspace`, `WorkspaceMember`, `RepositoryTestSuite`, `LibraryTests`, `SharedJob`, `ContinuousIntegrationJob`, `ContinuousIntegrationJobLayout`, `ContinuousIntegrationJobMatrix`). Combines workspace dependency closures with AST-derived `ModuleGraph` test import graphs and `conftest.py` propagation; invoked cross-package by root CI scripts.

> **Module docstring:** The CI test jobs a change needs. A workspace member is affected by a change to it or to
a member it depends on, and a test by a change to its library's member, to a member it
imports or to a test module it loads.

## Contents

- **Classes:** [`JobLayoutKey`](#class-joblayoutkey) (0 methods), [`MatrixKey`](#class-matrixkey) (0 methods), [`PytestFileName`](#class-pytestfilename) (0 methods), [`GitHubActionsName`](#class-githubactionsname) (0 methods), [`PytestOption`](#class-pytestoption) (0 methods), [`MemberDirectoryName`](#class-memberdirectoryname) (0 methods), [`WorkspaceMember`](#class-workspacemember) (2 methods), [`Workspace`](#class-workspace) (5 methods), [`LibraryTests`](#class-librarytests) (3 methods), [`RepositoryTestSuite`](#class-repositorytestsuite) (15 methods), [`SharedJob`](#class-sharedjob) (0 methods), [`ContinuousIntegrationJob`](#class-continuousintegrationjob) (1 methods), [`ContinuousIntegrationJobLayout`](#class-continuousintegrationjoblayout) (2 methods), [`ContinuousIntegrationJobMatrix`](#class-continuousintegrationjobmatrix) (2 methods)

## Classes

### Class `JobLayoutKey`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L34-L46`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L34-L46) | **Bases:** `StrEnum` | **Class references:** 10 prod, 0 test

The keys of the file declaring a `ContinuousIntegrationJobLayout`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MatrixKey`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L49-L59`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L49-L59) | **Bases:** `StrEnum` | **Class references:** 5 prod, 3 test

The keys of the matrix the CI workflow expands into its test jobs, which are the
inputs of its reusable test workflow.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PytestFileName`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L62-L80`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L62-L80) | **Bases:** `StrEnum` | **Class references:** 3 prod, 0 test

The parts of file names pytest gives a meaning to.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `GitHubActionsName`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L83-L96`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L83-L96) | **Bases:** `StrEnum` | **Class references:** 3 prod, 2 test

The names GitHub Actions gives a meaning to.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `PytestOption`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L99-L112`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L99-L112) | **Bases:** `StrEnum` | **Class references:** 2 prod, 0 test

The command-line options and values of pytest that the test jobs pass.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `MemberDirectoryName`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L115-L123`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L115-L123) | **Bases:** `StrEnum` | **Class references:** 1 prod, 0 test

The names of directories inside a workspace member.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `WorkspaceMember`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L130-L174`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L130-L174) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 11 prod, 3 test

A package of the uv workspace, as its `pyproject.toml` declares it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `directory` | `Path` | *(required)* | The directory of the member's `pyproject.toml`, relative to the repository root. |
| `distribution_name` | `str` | *(required)* | The canonical name of the member's distribution. |
| `dependency_names` | `frozenset[str]` | *(required)* | The canonical names of every distribution the member declares a dependency on. |

#### `WorkspaceMember.library_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L151-L155`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L151-L155) (5 LOC)

```python
@property
def library_name(self) -> str
```

**Explanation:** Property returning `self.directory.name` as the canonical CI library identifier under which tests and jobs for this workspace member are grouped (used across CI scripts and test suites).

**Contract (Docstring):** The name CI lists the member's tests under.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 9, tests: 6)
- Polymorphic/dynamic production references: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:426 (RepositoryTestSuite.library_names)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:445 (RepositoryTestSuite.library_members)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:471 (RepositoryTestSuite.test_libraries)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:480 (RepositoryTestSuite.test_libraries)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:711 (ContinuousIntegrationJob.to_matrix_entry)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:707 (ContinuousIntegrationJob.to_matrix_entry)` (+3 more)
- Test references: `test/cognitive_robot_abstract_machine_test/test_continuous_integration_jobs.py:59 (test_semantic_digital_twin_change_does_not_affect_krrood_core_tests)`, `test/cognitive_robot_abstract_machine_test/test_continuous_integration_jobs.py:95 (test_repository_jobs_run_every_library_once)`, `test/cognitive_robot_abstract_machine_test/test_continuous_integration_jobs.py:98 (test_repository_jobs_run_every_library_once)`, `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:73 (paths_by_library)`, `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:309 (test_shared_job_runs_only_its_affected_libraries)` (+1 more)

#### `WorkspaceMember.from_directory`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L158-L174`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L158-L174) (17 LOC)

```python
@classmethod
def from_directory(cls, *, repository_root: Path, directory: Path) -> WorkspaceMember
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `repository_root`: `Path` — The root of the repository.
- `directory`: `Path` — The member's directory, relative to the repository root.

**Returns:** `WorkspaceMember` — The member its `pyproject.toml` declares.

**Implementation Details:**
- Key calls: `cls`, `frozenset`, `canonicalize_name`, `Requirement`, `Pyproject.from_directory`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:256 (Workspace.from_repository_root)`

### Class `Workspace`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L178-L263`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L178-L263) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 3 prod, 5 test

The members of the repository's uv workspace.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `members` | `tuple[WorkspaceMember, ...]` | *(required)* | The members, in the order the workspace lists them. |

#### `Workspace.owner`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L188-L196`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L188-L196) (9 LOC)

```python
def owner(self, *, path: Path) -> WorkspaceMember | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `path`: `Path` — A path relative to the repository root.

**Returns:** `WorkspaceMember | None` — The member with the innermost directory holding the path, or none.

**Implementation Details:**
- Key calls: `max`, `len`, `path.is_relative_to`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:386 (RepositoryTestSuite.module_owners)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:588 (RepositoryTestSuite.affected_tests)`
- Test references: `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:117 (test_path_belongs_to_the_innermost_member)`

#### `Workspace.members_nested_in`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L198-L209`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L198-L209) (12 LOC)

```python
def members_nested_in(self, *, member: WorkspaceMember) -> tuple[WorkspaceMember, ...]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `member`: `WorkspaceMember` — A member of this workspace.

**Returns:** `tuple[WorkspaceMember, ...]` — The other members whose directories lie inside the member's.

**Implementation Details:**
- Key calls: `tuple`, `other.directory.is_relative_to`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:467 (RepositoryTestSuite.test_libraries)`

#### `Workspace.members_depending_on`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L211-L228`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L211-L228) (18 LOC)

```python
def members_depending_on(self, *, members: Iterable[WorkspaceMember]) -> frozenset[WorkspaceMember]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `members`: `Iterable[WorkspaceMember]` — Members of this workspace.

**Returns:** `frozenset[WorkspaceMember]` — Those members and every member depending on one of them, directly or through other members.

**Implementation Details:**
- Key calls: `frozenset`, `pending.pop`, `reached.add`, `pending.append`, `list`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:237 (Workspace.dependency_closures)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:592 (RepositoryTestSuite.affected_tests)`
- Test references: `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:138 (test_members_depending_on_each_other_in_a_cycle_are_all_affected)`

#### `Workspace.dependency_closures`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L231-L245`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L231-L245) (15 LOC)

```python
@cached_property
def dependency_closures(self) -> dict[WorkspaceMember, frozenset[WorkspaceMember]]
```

**Explanation:** Each member together with every member it depends on, directly or through
other members.

**Returns:** `dict[WorkspaceMember, frozenset[WorkspaceMember]]` — Returns `{member: frozenset((other for other in self.members if member in dependents[other])) for member in self.members}`.

**Implementation Details:**
- Key calls: `frozenset`, `self.members_depending_on`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:473 (RepositoryTestSuite.test_libraries)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:468 (RepositoryTestSuite.test_libraries)`

#### `Workspace.from_repository_root`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L248-L263`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L248-L263) (16 LOC)

```python
@classmethod
def from_repository_root(cls, *, repository_root: Path) -> Workspace
```

**Explanation:** Builds a `Workspace` by reading `[tool.uv.workspace].members` from the root `pyproject.toml` via `Pyproject.from_directory` and instantiating a `WorkspaceMember` from each member directory's `pyproject.toml`. Called by root CI matrix scripts to construct the monorepo dependency graph.

**Parameters:**
- `repository_root`: `Path` — The root of the repository, holding the workspace's `pyproject.toml`.

**Returns:** `Workspace` — The workspace it declares.

**Implementation Details:**
- Key calls: `cls`, `tuple`, `WorkspaceMember.from_directory`, `Path`, `Pyproject.from_directory`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 2)
- Cross-package callers: `scripts/select_continuous_integration_jobs.py:51 (main)`
- Test references: `test/cognitive_robot_abstract_machine_test/test_continuous_integration_jobs.py:41 (repository_tests)`, `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:61 (dependent_tests)`

### Class `LibraryTests`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L270-L324`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L270-L324) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 13 prod, 7 test

The tests of one library that a CI job runs.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `library_name` | `str` | *(required)* | The name CI lists the library under. |
| `test_paths` | `tuple[Path, ...]` | *(required)* | The test files and directories pytest runs, relative to the repository root. |

#### `LibraryTests.directory_suffix`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L286-L290`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L286-L290) (5 LOC)

```python
@classproperty
def directory_suffix(cls) -> str
```

**Explanation:** The suffix that follows a library's name in the name of its test directory.

**Returns:** `str` — Returns `'_test'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:430 (RepositoryTestSuite.library_names)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:458 (RepositoryTestSuite.test_libraries)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:491 (RepositoryTestSuite.test_directory)`
- Test references: `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:84 (library_test_directory)`

#### `LibraryTests.run`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L292-L310`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L292-L310) (19 LOC)

```python
def run(self, *, repository_root: Path, environment: dict[str, str]) -> bool
```

**Explanation:** Run pytest over the tests in a process of its own, with one worker per core.

**Parameters:**
- `repository_root`: `Path` — The root of the repository the test paths are in.
- `environment`: `dict[str, str]` — The variables added to the current environment for the run.

**Returns:** `bool` — Whether every test passed.

**Implementation Details:**
- Key calls: `subprocess.run`, `str`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (2 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Test references: `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:425 (test_library_tests_pass_with_their_environment)`, `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:438 (test_failing_library_tests_report_a_failure)`

#### `LibraryTests.from_test_paths_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L313-L324`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L313-L324) (12 LOC)

```python
@classmethod
def from_test_paths_json(cls, *, text: str) -> tuple[LibraryTests, ...]
```

**Explanation:** Deserializes the JSON-encoded `test_paths` mapping from a GitHub Actions matrix entry (`{library_name: [path, ...]}`) into an ordered tuple of `LibraryTests` objects ready for `LibraryTests.run()`. Invoked by the repository CI test runner script.

**Parameters:**
- `text`: `str` — The `MatrixKey.TEST_PATHS` of a matrix entry.

**Returns:** `tuple[LibraryTests, ...]` — The tests of each library it lists, in its order.

**Implementation Details:**
- Key calls: `tuple`, `cls`, `Path`, `json.loads(text).items`, `json.loads`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `scripts/run_library_tests.py:42 (main)`
- Test references: `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:379 (test_matrix_entry_gives_back_the_tests_of_each_library)`

### Class `RepositoryTestSuite`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L328-L648`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L328-L648) | **Decorators:** `@dataclass(kw_only=True, eq=False)` | **Class references:** 2 prod, 21 test

The tests of the repository, each assigned to the library CI lists it under, and the
modules each one loads.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `repository_root` | `Path` | *(required)* | The root of the repository. |
| `workspace` | `Workspace` | *(required)* | The workspace whose members the tests test. |
| `layout` | `ContinuousIntegrationJobLayout` | *(required)* | The layout naming the directories of the tests and the tests assigned by hand. |

#### `RepositoryTestSuite.module_graph`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L350-L365`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L350-L365) (16 LOC)

```python
@cached_property
def module_graph(self) -> ModuleGraph
```

**Explanation:** The modules of the tests and of every workspace member.

**Returns:** `ModuleGraph` — Returns `ModuleGraph.from_packages(package_directories=package_directories)`.

**Implementation Details:**
- Key calls: `ModuleGraph.from_packages`, `source.is_dir`, `package_directories.extend`, `sorted`, `source.iterdir`, `child.is_dir`, `child.name.isidentifier`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:375 (RepositoryTestSuite.module_names)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:502 (RepositoryTestSuite.imported_modules)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:516 (RepositoryTestSuite.imported_modules)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:533 (RepositoryTestSuite.loaded_test_modules)`

#### `RepositoryTestSuite.module_names`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L368-L376`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L368-L376) (9 LOC)

```python
@cached_property
def module_names(self) -> dict[Path, str]
```

**Explanation:** The dotted name of every module, keyed by its file relative to the repository
root.

**Returns:** `dict[Path, str]` — Returns `{path.relative_to(self.repository_root): name for name, path in self.module_graph.paths.items()}`.

**Implementation Details:**
- Key calls: `path.relative_to`, `self.module_graph.paths.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:385 (RepositoryTestSuite.module_owners)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:399 (RepositoryTestSuite.test_files)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:414 (RepositoryTestSuite.configuration_files)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:582 (RepositoryTestSuite.affected_tests)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:580 (RepositoryTestSuite.affected_tests)`
- Test references: `test/krrood_test/test_declared_dependencies.py:37 (run_with_blocked_modules)`, `test/krrood_test/test_declared_dependencies.py:71 (test_every_module_loads_with_only_declared_dependencies)`, `test/krrood_test/test_declared_dependencies.py:120 (test_a_distribution_declaring_a_core_lists_only_the_modules_of_its_core)`

#### `RepositoryTestSuite.module_owners`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L379-L389`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L379-L389) (11 LOC)

```python
@cached_property
def module_owners(self) -> dict[str, WorkspaceMember]
```

**Explanation:** The member shipping each of the workspace's modules, keyed by the module's
dotted name.

**Returns:** `dict[str, WorkspaceMember]` — Returns `owners`.

**Implementation Details:**
- Key calls: `self.module_names.items`, `self.workspace.owner`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:554 (RepositoryTestSuite.used_members)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:551 (RepositoryTestSuite.used_members)`

#### `RepositoryTestSuite.test_files`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L392-L405`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L392-L405) (14 LOC)

```python
@cached_property
def test_files(self) -> dict[str, Path]
```

**Explanation:** The test files in the test directories of the libraries, keyed by their dotted
module name.

**Returns:** `dict[str, Path]` — Returns `{name: path for path, name in self.module_names.items() if self.test_directory(path=path) is not None and (path.name.startswith(PytestFileName.TEST_PREFIX) or path.name.endswith(Py`.

**Implementation Details:**
- Key calls: `self.module_names.items`, `self.test_directory`, `path.name.startswith`, `path.name.endswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:432 (RepositoryTestSuite.library_names)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:456 (RepositoryTestSuite.test_libraries)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:476 (RepositoryTestSuite.test_libraries)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:601 (RepositoryTestSuite.affected_tests)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:618 (RepositoryTestSuite.all_tests)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:628 (RepositoryTestSuite.library_tests)`

#### `RepositoryTestSuite.configuration_files`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L408-L417`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L408-L417) (10 LOC)

```python
@cached_property
def configuration_files(self) -> dict[str, Path]
```

**Explanation:** The `conftest.py` files of the tests, keyed by their dotted module name.

**Returns:** `dict[str, Path]` — Returns `{name: path for path, name in self.module_names.items() if path.is_relative_to(self.layout.tests_directory) and path.name == PytestFileName.CONFIGURATION}`.

**Implementation Details:**
- Key calls: `self.module_names.items`, `path.is_relative_to`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:595 (RepositoryTestSuite.affected_tests)`

#### `RepositoryTestSuite.library_names`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L420-L438`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L420-L438) (19 LOC)

```python
@cached_property
def library_names(self) -> tuple[str, ...]
```

**Explanation:** Cached property returning all valid CI library names in deterministic order: first every workspace member's `library_name` in workspace declaration order, followed alphabetically by any `<name>_test` directory prefix under `tests_directory` that does not correspond to a workspace member.

**Contract (Docstring):** Every library CI can list: one per member, then one per test directory named
after no member, in name order.

**Returns:** `tuple[str, ...]`

**Implementation Details:**
- Key calls: `tuple`, `sorted`, `directory.name.removesuffix`, `self.test_directory`, `self.test_files.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 4, tests: 4)
- Cross-package callers: `scripts/select_continuous_integration_jobs.py:68 (main)`
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:626 (RepositoryTestSuite.library_tests)`
- Test references: `test/cognitive_robot_abstract_machine_test/test_continuous_integration_jobs.py:92 (test_repository_jobs_run_every_library_once)`, `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:312 (test_shared_job_runs_only_its_affected_libraries)`, `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:333 (test_shared_job_checking_rules_runs_without_affected_libraries)`, `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:363 (test_layout_naming_a_library_without_tests_is_rejected)`

#### `RepositoryTestSuite.library_members`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L441-L445`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L441-L445) (5 LOC)

```python
@cached_property
def library_members(self) -> dict[str, WorkspaceMember]
```

**Explanation:** The member of each library named after one.

**Returns:** `dict[str, WorkspaceMember]` — Returns `{member.library_name: member for member in self.workspace.members}`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:461 (RepositoryTestSuite.test_libraries)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:602 (RepositoryTestSuite.affected_tests)`

#### `RepositoryTestSuite.test_libraries`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L448-L481`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L448-L481) (34 LOC)

```python
@cached_property
def test_libraries(self) -> dict[str, str]
```

**Explanation:** Cached property assigning every discovered test module to its owning CI library. Defaults to the `<lib>_test` directory name, refines nested workspace packages (such as `krrood-*` nested under `krrood`) to the nested member with the smallest `dependency_closures` covering all `used_members(module)`, and finally applies explicit overrides from `layout.assigned_tests`.

**Contract (Docstring):** The library of each test file, keyed by its dotted module name. A test belongs
to its `ContinuousIntegrationJobLayout.assigned_tests` library, else to the member its test directory is
named after or, where members nested in that one depend on every member the
test uses, to the one of those depending on the fewest members.

**Returns:** `dict[str, str]`

**Implementation Details:**
- Key calls: `self.test_files.items`, `any`, `path.is_relative_to`, `self.test_directory(path=path).name.removesuffix`, `self.test_directory`, `self.library_members.get`, `self.used_members`, `self.workspace.members_nested_in`, `min`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:602 (RepositoryTestSuite.affected_tests)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:634 (RepositoryTestSuite.library_tests)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:631 (RepositoryTestSuite.library_tests)`
- Test references: `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:152 (test_test_of_nested_members_belongs_to_the_least_dependent_covering_member)`

#### `RepositoryTestSuite.test_directory`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L483-L493`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L483-L493) (11 LOC)

```python
def test_directory(self, *, path: Path) -> Path | None
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `path`: `Path` — A path relative to the repository root.

**Returns:** `Path | None` — The test directory of a library that holds the path, or none.

**Implementation Details:**
- Key calls: `len`, `parts[0].endswith`, `path.relative_to`, `path.is_relative_to`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:400 (RepositoryTestSuite.test_files)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:432 (RepositoryTestSuite.library_names)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:457 (RepositoryTestSuite.test_libraries)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:584 (RepositoryTestSuite.affected_tests)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:606 (RepositoryTestSuite.affected_tests)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:629 (RepositoryTestSuite.library_tests)` (+1 more)

#### `RepositoryTestSuite.imported_modules`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L496-L519`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L496-L519) (24 LOC)

```python
@functools.cache
def imported_modules(self, *, module: str) -> tuple[str, ...]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `module`: `str` — The dotted name of a module of the tests.

**Returns:** `tuple[str, ...]` — Every module it imports anywhere in its source, parent packages included.

**Implementation Details:**
- Key calls: `tuple`, `self.module_graph.loaded_modules`, `ast.walk`, `ast.parse`, `path.read_text`, `str`, `isinstance`, `module.rpartition`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:538 (RepositoryTestSuite.loaded_test_modules)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:553 (RepositoryTestSuite.used_members)`

#### `RepositoryTestSuite.loaded_test_modules`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L522-L541`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L522-L541) (20 LOC)

```python
@functools.cache
def loaded_test_modules(self, *, module: str) -> frozenset[str]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `module`: `str` — The dotted name of a module of the tests.

**Returns:** `frozenset[str]` — The module, the packages above it and every module of the tests it loads, directly or through other modules of the tests.

**Implementation Details:**
- Key calls: `frozenset`, `pending.pop`, `loaded.add`, `pending.extend`, `self.imported_modules`, `imported.partition`, `set`, `'.'.join`, `range`, `len` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:552 (RepositoryTestSuite.used_members)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:596 (RepositoryTestSuite.affected_tests)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:605 (RepositoryTestSuite.affected_tests)`

#### `RepositoryTestSuite.used_members`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L544-L555`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L544-L555) (12 LOC)

```python
@functools.cache
def used_members(self, *, module: str) -> frozenset[WorkspaceMember]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `module`: `str` — The dotted name of a module of the tests.

**Returns:** `frozenset[WorkspaceMember]` — The members whose modules it imports, directly or through other modules of the tests.

**Implementation Details:**
- Key calls: `frozenset`, `self.loaded_test_modules`, `self.imported_modules`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:462 (RepositoryTestSuite.test_libraries)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:604 (RepositoryTestSuite.affected_tests)`

#### `RepositoryTestSuite.affected_tests`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L557-L612`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L557-L612) (56 LOC)

```python
def affected_tests(self, *, changed_paths: Iterable[Path]) -> tuple[LibraryTests, ...]
```

**Explanation:** Computes the exact minimal tuple of `LibraryTests` affected by `changed_paths`. Ignores `layout.documentation_paths`, falls back to `all_tests()` if any changed file lies outside all workspace members and tests (e.g., root config/workflows), otherwise propagates changes across reverse workspace dependencies (`members_depending_on`), direct/transitive test imports (`used_members`, `loaded_test_modules`), changed non-Python files in test directories, and affected `conftest.py` subtrees.

**Parameters:**
- `changed_paths`: `Iterable[Path]` — The paths a change touches, relative to the repository root.

**Returns:** `tuple[LibraryTests, ...]` — The tests that change can affect, per library in the order of `library_names`. A path outside every member, the tests and `ContinuousIntegrationJobLayout.documentation_paths` affects every test, as does a `conftest.py` loading a changed test module affect every test below it.

**Implementation Details:**
- Key calls: `self.library_tests`, `self.test_files.items`, `self.library_members.get`, `self.used_members`, `self.loaded_test_modules`, `self.test_directory`, `any`, `path.is_relative_to`, `self.configuration_files.items`, `self.workspace.members_depending_on` (+6 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 9)
- Cross-package callers: `scripts/select_continuous_integration_jobs.py:63 (main)`
- Test references: `test/cognitive_robot_abstract_machine_test/test_continuous_integration_jobs.py:56 (test_semantic_digital_twin_change_does_not_affect_krrood_core_tests)`, `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:176 (test_member_change_affects_the_tests_of_the_members_depending_on_it)`, `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:194 (test_nested_member_change_affects_only_the_tests_depending_on_it)`, `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:215 (test_change_to_a_test_helper_affects_the_tests_loading_it)`, `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:234 (test_change_to_test_data_affects_every_test_of_its_directory)` (+4 more)

#### `RepositoryTestSuite.all_tests`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L614-L618`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L614-L618) (5 LOC)

```python
def all_tests(self) -> tuple[LibraryTests, ...]
```

**Explanation:** Returns `LibraryTests` covering every discovered test module in the repository by calling `self.library_tests(selected_modules=set(self.test_files))`. Used as the fallback when root-level repository files change or for full scheduled CI runs.

**Returns:** `tuple[LibraryTests, ...]` — Every test, per library in the order of `library_names`.

**Implementation Details:**
- Key calls: `self.library_tests`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 3)
- Cross-package callers: `scripts/select_continuous_integration_jobs.py:54 (main)`
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:590 (RepositoryTestSuite.affected_tests)`
- Test references: `test/cognitive_robot_abstract_machine_test/test_continuous_integration_jobs.py:89 (test_repository_jobs_run_every_library_once)`, `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:292 (test_change_outside_every_member_affects_all_tests)`, `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:362 (test_layout_naming_a_library_without_tests_is_rejected)`

#### `RepositoryTestSuite.library_tests`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L620-L648`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L620-L648) (29 LOC)

```python
def library_tests(self, *, selected_modules: set[str]) -> tuple[LibraryTests, ...]
```

**Explanation:** Groups `selected_modules` into per-library `LibraryTests` tuples ordered by `self.library_names`. Collapses a library's test list to its whole `<lib>_test` directory path whenever every test in that directory is selected and owned exclusively by that library; otherwise lists sorted individual test file paths.

**Parameters:**
- `selected_modules`: `set[str]` — The dotted names of the selected test files.

**Returns:** `tuple[LibraryTests, ...]` — The selected tests of each library that has one. A library runs its whole test directory when every test in it is selected and its own.

**Implementation Details:**
- Key calls: `tuple`, `selected_paths.items`, `self.test_directory`, `sorted`, `library_tests.append`, `LibraryTests`, `self.test_files.items`, `directory_libraries.setdefault(directory, set()).add`, `directory_libraries.setdefault`, `set` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:598 (RepositoryTestSuite.affected_tests)`, `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:618 (RepositoryTestSuite.all_tests)`

### Class `SharedJob`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L655-L675`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L655-L675) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 0 test

A CI job that runs the tests of several libraries, as
`ContinuousIntegrationJobLayout` declares it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The name of the job, which its cache is saved under. |
| `library_names` | `tuple[str, ...]` | *(required)* | The libraries whose tests the job runs. |
| `check_rules` | `bool` | `False` | Whether the job first checks the code a pull request changes against the rules that have a checker, which makes it run for every change. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ContinuousIntegrationJob`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L679-L716`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L679-L716) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 4 prod, 7 test

A CI job running the tests of one or more libraries.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The name of the job, which its cache is saved under. |
| `libraries` | `tuple[LibraryTests, ...]` | *(required)* | The tests the job runs. |
| `check_rules` | `bool` | `False` | Whether the job first checks the code a pull request changes against the rules that have a checker. |

#### `ContinuousIntegrationJob.to_matrix_entry`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L700-L716`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L700-L716) (17 LOC)

```python
def to_matrix_entry(self) -> dict[str, Any]
```

**Explanation:** Implementation defined in source.

**Returns:** `dict[str, Any]` — The job as an entry of the matrix the CI workflow expands.

**Implementation Details:**
- Key calls: `json.dumps`, `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:869 (ContinuousIntegrationJobMatrix.to_json)`

### Class `ContinuousIntegrationJobLayout`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L720-L850`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L720-L850) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 5 prod, 24 test

How the tests of the libraries are divided into CI jobs: the libraries of a shared
job run together, every other library in a job of its own.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tests_directory` | `Path` | *(required)* | The directory holding the test directory of each library, relative to the repository root. A library's test directory is named after it, followed by `LibraryTests.directory_suffix`. |
| `documentation_paths` | `tuple[Path, ...]` | *(required)* | The paths of the repository's own documentation, relative to the repository root, whose change affects no test. |
| `shared_jobs` | `tuple[SharedJob, ...]` | *(required)* | The jobs running the tests of several libraries. |
| `assigned_tests` | `tuple[LibraryTests, ...]` | *(required)* | The tests assigned to a library by hand: those that load the modules of members other than by importing them, such as in a subprocess. |
| `test_environments` | `dict[str, dict[str, str]]` | *(required)* | The environment variables the tests of a library need set before Python starts, by library. |

#### `ContinuousIntegrationJobLayout.jobs_running`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L756-L818`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L756-L818) (63 LOC)

```python
def jobs_running(self, *, affected_tests: Iterable[LibraryTests], known_library_names: Iterable[str]) -> tuple[ContinuousIntegrationJob, ...]
```

**Explanation:** Partitions `affected_tests` into `ContinuousIntegrationJob` tuples according to `self.shared_jobs` and standalone per-library jobs. Validates that every library referenced in `assigned_tests`, `test_environments`, and `shared_jobs` exists in `known_library_names` (raising `UnknownContinuousIntegrationLibraryError` otherwise), and always retains shared jobs marked `check_rules=True` even when zero tests are affected.

**Parameters:**
- `affected_tests`: `Iterable[LibraryTests]` — The tests to run.
- `known_library_names`: `Iterable[str]` — Every library CI can list, in the order of the jobs that run one library alone.

**Returns:** `tuple[ContinuousIntegrationJob, ...]` — The jobs running exactly those tests. A shared job that checks the rules is kept even when none of its libraries is affected.

**Implementation Details:**
- Key calls: `tuple`, `ContinuousIntegrationJob`, `set(shared_job.library_names).difference`, `set`, `UnknownContinuousIntegrationLibraryError`, `sorted`, `shared_library_names.update`, `shared_jobs.append`, `library_names_by_table.items`, `library_names.difference`
- Raises: `UnknownContinuousIntegrationLibraryError` (When a shared job, the assigned tests or the test environments name an unknown library.)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `scripts/select_continuous_integration_jobs.py:66 (main)`
- Test references: `test/cognitive_robot_abstract_machine_test/test_continuous_integration_jobs.py:90 (test_repository_jobs_run_every_library_once)`, `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:310 (test_shared_job_runs_only_its_affected_libraries)`, `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:332 (test_shared_job_checking_rules_runs_without_affected_libraries)`, `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:361 (test_layout_naming_a_library_without_tests_is_rejected)`

#### `ContinuousIntegrationJobLayout.from_toml`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L821-L850`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L821-L850) (30 LOC)

```python
@classmethod
def from_toml(cls, *, text: str) -> ContinuousIntegrationJobLayout
```

**Explanation:** Parses a CI job-layout TOML document via `tomllib.loads` into a frozen `ContinuousIntegrationJobLayout`, reading `tests_directory`, optional `documentation_paths`, `shared_jobs` (`SharedJob` entries), `assigned_tests` (`LibraryTests` entries), and per-library `test_environments` mappings. Called cross-package by root CI selection and runner scripts.

**Parameters:**
- `text`: `str` — The content of a file declaring a layout.

**Returns:** `ContinuousIntegrationJobLayout` — The layout it describes.

**Implementation Details:**
- Key calls: `cls`, `Path`, `tuple`, `layout.get`, `SharedJob`, `job.get`, `LibraryTests`, `layout.get(JobLayoutKey.ASSIGNED_TESTS, {}).items`, `tomllib.loads`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 0, dynamic: 0, tests: 4)
- Cross-package callers: `scripts/run_library_tests.py:34 (main)`, `scripts/select_continuous_integration_jobs.py:46 (main)`
- Test references: `test/cognitive_robot_abstract_machine_test/test_continuous_integration_jobs.py:27 (repository_layout)`, `test/krrood_test/test_development_tools/dataset/library_test_runs/environment_check.py:22 (test_environment_of_base_is_set)`, `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:47 (dependent_layout)`, `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:357 (test_layout_naming_a_library_without_tests_is_rejected)`

### Class `ContinuousIntegrationJobMatrix`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L854-L881`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L854-L881) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 3 test

The test jobs of one CI run, as the matrix its workflow expands.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `jobs` | `tuple[ContinuousIntegrationJob, ...]` | *(required)* | The jobs, in the order the matrix lists them. |

#### `ContinuousIntegrationJobMatrix.to_json`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L864-L870`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L864-L870) (7 LOC)

```python
def to_json(self) -> str
```

**Explanation:** Serializes `self.jobs` into the JSON string `{"include": [...]}` expected by GitHub Actions `fromJSON(...)` dynamic strategy matrices, encoding each job via `ContinuousIntegrationJob.to_matrix_entry()`.

**Returns:** `str` — The matrix in the JSON form GitHub Actions reads with `fromJSON`.

**Implementation Details:**
- Key calls: `json.dumps`, `job.to_matrix_entry`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 2)
- Cross-package callers: `scripts/select_continuous_integration_jobs.py:73 (main)`
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:881 (ContinuousIntegrationJobMatrix.write_github_output)`
- Test references: `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:375 (test_matrix_entry_gives_back_the_tests_of_each_library)`, `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:396 (test_matrix_is_appended_to_the_step_output)`

#### `ContinuousIntegrationJobMatrix.write_github_output`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py:L872-L881`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/continuous_integration_jobs.py#L872-L881) (10 LOC)

```python
def write_github_output(self, *, output_file: Path) -> None
```

**Explanation:** Appends `matrix=<json>\n` to the GitHub Actions step output file (`output_file`, typically `$GITHUB_OUTPUT`) so downstream workflow jobs can expand the computed test matrix.

**Contract (Docstring):** Append the matrix to a step's output file as its
`GitHubActionsName.MATRIX_OUTPUT`.

**Parameters:**
- `output_file`: `Path` — The file `GitHubActionsName.OUTPUT_FILE_VARIABLE` names.

**Returns:** `None`

**Implementation Details:**
- Key calls: `output_file.open`, `output.write`, `self.to_json`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 0, dynamic: 0, tests: 1)
- Cross-package callers: `scripts/select_continuous_integration_jobs.py:75 (main)`
- Test references: `test/krrood_test/test_development_tools/test_continuous_integration_jobs.py:394 (test_matrix_is_appended_to_the_step_output)`
