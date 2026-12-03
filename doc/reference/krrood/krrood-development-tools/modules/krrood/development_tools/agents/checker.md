[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../../README.md)

# Module `krrood.development_tools.agents.checker`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py) (337 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 8 classes, 0 top-level functions, 11 total functions/methods (10 active, 0 test-only, 1 unreferenced)

## Overview

Defines the core static-analysis framework behind `krrood check`: frozen `CodeRuleViolation` diagnostics, abstract `CodeRuleChecker`, git diff line trackers (`ChangedLines`, `StagedLines`, `LinesChangedSince`) parsing zero-context hunks with rename detection, and the `CodeRulesCheck` runner that executes checkers and filters violations to changed lines.

> **Module docstring:** The base every code rule checker extends, and the violations checkers report.

## Contents

- **Classes:** [`CodeRuleViolation`](#class-coderuleviolation) (2 methods), [`CodeRuleChecker`](#class-coderulechecker) (1 methods), [`GitArgument`](#class-gitargument) (0 methods), [`DifferencePattern`](#class-differencepattern) (0 methods), [`ChangedLines`](#class-changedlines) (4 methods), [`StagedLines`](#class-stagedlines) (1 methods), [`LinesChangedSince`](#class-lineschangedsince) (2 methods), [`CodeRulesCheck`](#class-coderulescheck) (1 methods)

## Classes

### Class `CodeRuleViolation`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:L23-L59`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py#L23-L59) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 32 prod, 0 test

One place in a source file that breaks a rule.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `path` | `Path` | *(required)* | The file breaking the rule. |
| `first_line` | `int` | *(required)* | The first line of the offending code, counting from one. |
| `last_line` | `int` | *(required)* | The last line of the offending code, counting from one. |
| `description` | `str` | *(required)* | What is wrong and how to fix it, as one sentence fragment. |

#### `CodeRuleViolation.touches`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:L48-L53`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py#L48-L53) (6 LOC)

```python
def touches(self, *, lines: set[int]) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `lines`: `set[int]` — Line numbers in the file.

**Returns:** `bool` — Whether any of them falls within the offending code.

**Implementation Details:**
- Key calls: `any`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:334 (CodeRulesCheck.violations)`

#### `CodeRuleViolation.render`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:L55-L59`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py#L55-L59) (5 LOC)

```python
def render(self) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — The violation as it is printed.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `CodeRuleChecker`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:L66-L78`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py#L66-L78) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 25 prod, 2 test

Finds the code that breaks one agent rule, the rule that names this checker.

Checkers are frozen so that a rule holding one stays hashable.

#### `CodeRuleChecker.violations`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:L74-L78`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py#L74-L78) (5 LOC)

```python
@abstractmethod
def violations(self, *, path: Path) -> Iterator[CodeRuleViolation]
```

**Explanation:** Abstract interface declaration that concrete subclasses must implement.

**Parameters:**
- `path`: `Path` — A Python source file.

**Returns:** `Iterator[CodeRuleViolation]` — Every place in it that breaks the rule.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overridden by: `cognitive_robot_abstract_machine.orm_interface_imports.ModuleLevelOrmInterfaceImportChecker.violations`, `krrood.development_tools.agents.core_boundary.CoreBoundaryChecker.violations`, `krrood.development_tools.agents.docstring_presence.MissingDocstringChecker.violations`, `krrood.development_tools.agents.field_accessor_definition.HandWrittenFieldAccessorChecker.violations`, `krrood.development_tools.agents.leading_preposition.LeadingPrepositionChecker.violations`, `krrood.development_tools.agents.positional_parameters.PositionalFieldsChecker.violations`, `krrood.development_tools.agents.positional_parameters.PositionalParametersChecker.violations`, `krrood.development_tools.agents.prose_length.ProseLengthChecker.violations` (+1 more)
- Polymorphic/dynamic production references: `krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:333 (CodeRulesCheck.violations)`
- Test references: `test/krrood_test/test_development_tools/test_positional_parameters.py:31 (reported_first_lines)`

### Class `GitArgument`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:L84-L148`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py#L84-L148) | **Bases:** `StrEnum` | **Class references:** 14 prod, 2 test

The git subcommands and options listing a change without surrounding context.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `DifferencePattern`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:L151-L165`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py#L151-L165) | **Bases:** `StrEnum` | **Class references:** 2 prod, 0 test

The patterns read from the output of `git diff`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ChangedLines`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:L169-L249`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py#L169-L249) | **Bases:** `ABC` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 3 prod, 0 test

The lines a change adds or alters in the files of a git repository.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `repository` | `Path` | *(required)* | The directory of the git repository the change is made in. |

#### `ChangedLines.compared_version`

- **Kind:** `abstract_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:L181-L184`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py#L181-L184) (4 LOC)

```python
@property
@abstractmethod
def compared_version(self) -> tuple[str, ...]
```

**Explanation:** The arguments of `git diff` naming what the change is compared with.

**Returns:** `tuple[str, ...]`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `krrood.development_tools.agents.checker.StagedLines.compared_version`, `krrood.development_tools.agents.checker.LinesChangedSince.compared_version`
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:197 (ChangedLines.differences_by_path)`

#### `ChangedLines.differences_by_path`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:L187-L217`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py#L187-L217) (31 LOC)

```python
@cached_property
def differences_by_path(self) -> dict[Path, str]
```

**Explanation:** Cached property that invokes `git diff <compared_version> --unified=0 --no-color --find-renames -- *.py` via `run_git()`, slices the output by `diff --git a/... b/...` file headers, resolves each target path against `git rev-parse --show-toplevel`, and maps each resolved `Path` to its unified diff slice. Raises `GitCommandFailed` if git fails, enabling `find_changed_lines()` to extract touched line numbers in O(1) lookup per file.

**Contract (Docstring):** The differences of each changed Python file, keyed by its resolved path after the
change; a moved file lists only the lines its move changed.

**Returns:** `dict[Path, str]`

**Implementation Details:**
- Key calls: `(top_level / header[1]).resolve`, `header.end`, `zip`, `Path`, `self.run_git(arguments=(GitArgument.PARSE_REVISION, GitArgument.SHOW_TOP_LEVEL)).strip`, `self.run_git`, `header.start`, `len`, `list`, `re.finditer`
- Raises: `GitCommandFailed` (If git cannot list the change.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:225 (ChangedLines.find_changed_lines)`

#### `ChangedLines.find_changed_lines`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:L219-L233`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py#L219-L233) (15 LOC)

```python
def find_changed_lines(self, *, path: Path) -> set[int]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `path`: `Path` — A file in the repository.

**Returns:** `set[int]` — The line numbers, in the changed file, that the change adds or alters.

**Implementation Details:**
- Key calls: `re.finditer`, `int`, `lines.update`, `range`, `set`, `self.differences_by_path.get`, `path.resolve`
- Raises: `GitCommandFailed` (If git cannot list the change.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:328 (CodeRulesCheck.violations)`
- Test references: `test/krrood_test/test_development_tools/test_checker.py:64 (test_listing_the_staged_change_outside_a_repository_fails)`

#### `ChangedLines.run_git`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:L235-L249`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py#L235-L249) (15 LOC)

```python
def run_git(self, *, arguments: tuple[str, ...]) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `arguments`: `tuple[str, ...]` — The git subcommand and its arguments.

**Returns:** `str` — What git printed.

**Implementation Details:**
- Key calls: `GitCommandFailed`, `subprocess.run`
- Raises: `GitCommandFailed` (If git exits with an error.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:194 (ChangedLines.differences_by_path)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:210 (ChangedLines.differences_by_path)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:286 (LinesChangedSince.find_changed_files)`

### Class `StagedLines`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:L253-L261`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py#L253-L261) | **Bases:** `ChangedLines` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 7 test

The lines a commit being prepared adds or changes.

#### `StagedLines.compared_version`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:L260-L261`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py#L260-L261) (2 LOC)

```python
@property
@override
def compared_version(self) -> tuple[str, ...]
```

**Explanation (Inherited from `krrood.development_tools.agents.checker.ChangedLines.compared_version`):** The arguments of `git diff` naming what the change is compared with.

Read-only property returning `(GitArgument.CACHED,)`.

**Returns:** `tuple[str, ...]` — Returns `(GitArgument.CACHED,)`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.checker.ChangedLines.compared_version) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.development_tools.agents.checker.ChangedLines.compared_version`

### Class `LinesChangedSince`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:L265-L296`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py#L265-L296) | **Bases:** `ChangedLines` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 7 test

The lines the working tree adds or alters since a revision, staged or not.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `revision` | `str` | *(required)* | The git revision the working tree is compared with, such as a commit or a branch. |

#### `LinesChangedSince.compared_version`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:L277-L278`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py#L277-L278) (2 LOC)

```python
@property
@override
def compared_version(self) -> tuple[str, ...]
```

**Explanation (Inherited from `krrood.development_tools.agents.checker.ChangedLines.compared_version`):** The arguments of `git diff` naming what the change is compared with.

Read-only property returning `(self.revision,)`.

**Returns:** `tuple[str, ...]` — Returns `(self.revision,)`.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.checker.ChangedLines.compared_version) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.development_tools.agents.checker.ChangedLines.compared_version`

#### `LinesChangedSince.find_changed_files`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:L280-L296`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py#L280-L296) (17 LOC)

```python
def find_changed_files(self) -> list[Path]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[Path]` — The tracked Python files the working tree adds or modifies since `revision`.

**Implementation Details:**
- Key calls: `names.splitlines`, `self.run_git`
- Raises: `GitCommandFailed` (If git cannot resolve the revision.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:322 (CommandLine.check_files)`
- Test references: `test/krrood_test/test_development_tools/test_checker.py:108 (test_the_changed_files_are_the_python_files_modified_or_added)`, `test/krrood_test/test_development_tools/test_checker.py:120 (test_comparing_with_an_unknown_revision_fails)`

### Class `CodeRulesCheck`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:L303-L337`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py#L303-L337) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 5 test

Runs a set of checkers over a set of files.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `checkers` | `tuple[CodeRuleChecker, ...]` | *(required)* | The checkers to run. |
| `changed_lines` | `ChangedLines \| None` | `None` | The change whose code alone is checked; none to check all of it. |

#### `CodeRulesCheck.violations`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py:L318-L337`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/checker.py#L318-L337) (20 LOC)

```python
def violations(self, *, paths: Sequence[Path]) -> list[CodeRuleViolation]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `paths`: `Sequence[Path]` — The Python files to check.

**Returns:** `list[CodeRuleViolation]` — Their violations, file by file, top to bottom.

**Implementation Details:**
- Key calls: `self.changed_lines.find_changed_lines`, `checker.violations`, `violation.touches`, `violations.extend`, `sorted`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:329 (CommandLine.check_files)`
- Test references: `test/krrood_test/test_development_tools/test_checker.py:40 (test_only_code_the_staged_change_touches_is_reported)`, `test/krrood_test/test_development_tools/test_checker.py:55 (test_every_violation_is_reported_without_a_staged_change)`, `test/krrood_test/test_development_tools/test_checker.py:83 (test_only_code_changed_since_the_revision_is_reported)`, `test/krrood_test/test_development_tools/test_checker.py:147 (test_code_a_moved_file_keeps_is_not_reported)`
