[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../README.md)

# Module `krrood.development_tools.command_line`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/command_line.py`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/command_line.py) (340 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Executable:** Contains `if __name__ == '__main__':` entry point
- **Definitions:** 3 classes, 0 top-level functions, 9 total functions/methods (9 active, 0 test-only, 0 unreferenced)

## Overview

Main CLI entry point for the `krrood` console script (`CommandLine.main`), defining `Option`, `ExitStatus` (pre-commit conventions: `0` unchanged/clean, `1` modified/stale/violations), and subcommand dispatchers for `format`, `agents-md`, `skills`, `issue-forms`, `issue-answer`, and `check`.

> **Module docstring:** The `krrood` command.

## Contents

- **Classes:** [`Option`](#class-option) (0 methods), [`ExitStatus`](#class-exitstatus) (0 methods), [`CommandLine`](#class-commandline) (9 methods)

## Classes

### Class `Option`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:L41-L70`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/command_line.py#L41-L70) | **Bases:** `StrEnum` | **Class references:** 7 prod, 21 test

The command line options of the subcommands.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ExitStatus`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:L73-L86`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/command_line.py#L73-L86) | **Bases:** `IntEnum` | **Class references:** 15 prod, 31 test

The exit status of a subcommand, following pre-commit's convention for hooks.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `CommandLine`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:L93-L336`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/command_line.py#L93-L336) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 37 test

The `krrood` command line: its subcommands, their arguments and running the one a
command line names.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `program_name` | `str` | `Subcommand.program_name` | The name the command is invoked by. |

#### `CommandLine.main`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Entry Point) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:L105-L116`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/command_line.py#L105-L116) (12 LOC)

```python
@classmethod
def main(cls, *, command_line: Sequence[str] | None=None) -> int
```

**Explanation:** Primary console entry point registered as `[project.scripts].krrood` in `pyproject.toml`. Configures `logging.basicConfig` at `INFO` level, constructs a `CommandLine`, parses `command_line` (or `sys.argv[1:]` when `None`) via `self.parser`, and dispatches to the bound subcommand handler returning its `ExitStatus` integer.

**Contract (Docstring):** Run the subcommand the command line names.

**Parameters:**
- `command_line`: `Sequence[str] | None` = `None` — The arguments after the program name; the process's own when omitted.

**Returns:** `int` — The subcommand's exit status.

**Implementation Details:**
- Key calls: `arguments.run`, `interface.parser.parse_args`, `cls`, `logging.basicConfig`

**Usage & Call Sites:**
- Status: **🟢 Active (Entry Point)** — CLI entry point in pyproject.toml; Invoked from module __main__ block (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 39)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:340 (<module>)`
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:391 (test_agents_md_command_writes_a_new_file)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:408 (test_agents_md_command_replaces_a_hand_written_file)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:421 (test_agents_md_command_succeeds_when_the_file_is_current)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:422 (test_agents_md_command_succeeds_when_the_file_is_current)`, `test/krrood_test/test_development_tools/test_agents_instructions.py:434 (test_check_fails_on_an_edited_file_without_rewriting_it)` (+34 more)

#### `CommandLine.parser`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:L119-L195`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/command_line.py#L119-L195) (77 LOC)

```python
@cached_property
def parser(self) -> argparse.ArgumentParser
```

**Explanation:** Cached property constructing the `argparse.ArgumentParser` for `krrood` with six required subparsers: `format` (paths), `agents-md` (`--check`), `skills` (`--check`), `issue-forms` (`--check`), `issue-answer` (`--form`, `--field`), and `check` (paths plus mutually exclusive `--all-lines` / `--since REVISION`), binding each subparser's `run` default to its `CommandLine` handler method.

**Contract (Docstring):** The parser for every subcommand, each bound to the method that runs it.

**Returns:** `argparse.ArgumentParser`

**Implementation Details:**
- Key calls: `check_parser.set_defaults`, `changed_lines_options.add_argument`, `check_parser.add_mutually_exclusive_group`, `check_parser.add_argument`, `subparsers.add_parser`, `issue_answer_parser.set_defaults`, `issue_answer_parser.add_argument`, `issue_forms_parser.set_defaults`, `issue_forms_parser.add_argument`, `skills_parser.set_defaults` (+7 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:115 (CommandLine.main)`

#### `CommandLine.format_files`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:L197-L206`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/command_line.py#L197-L206) (10 LOC)

```python
def format_files(self, *, arguments: argparse.Namespace) -> ExitStatus
```

**Explanation:** Format the files named on the command line.

**Parameters:**
- `arguments`: `argparse.Namespace` — The parsed command line.

**Returns:** `ExitStatus` — `ExitStatus.FAILURE` if any file was modified.

**Implementation Details:**
- Key calls: `DocstringFormatter().format_files`, `DocstringFormatter`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:131 (CommandLine.parser)`

#### `CommandLine.generate_agents_instructions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:L208-L223`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/command_line.py#L208-L223) (16 LOC)

```python
def generate_agents_instructions(self, *, arguments: argparse.Namespace) -> ExitStatus
```

**Explanation:** Generate, or with `Option.CHECK` verify, the `AGENTS.md` of the current
directory.

**Parameters:**
- `arguments`: `argparse.Namespace` — The parsed command line.

**Returns:** `ExitStatus` — `ExitStatus.FAILURE` if the file was rewritten or is stale.

**Implementation Details:**
- Key calls: `self.generate_files`, `AgentsInstructions.from_repository`, `Path.cwd`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:142 (CommandLine.parser)`

#### `CommandLine.generate_skill_instructions`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:L225-L239`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/command_line.py#L225-L239) (15 LOC)

```python
def generate_skill_instructions(self, *, arguments: argparse.Namespace) -> ExitStatus
```

**Explanation:** Generate, or with `Option.CHECK` verify, the `SKILL.md` of every skill
the current directory declares.

**Parameters:**
- `arguments`: `argparse.Namespace` — The parsed command line.

**Returns:** `ExitStatus` — `ExitStatus.FAILURE` if a file was rewritten or is stale.

**Implementation Details:**
- Key calls: `self.generate_files`, `RepositorySkills`, `Path.cwd`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:153 (CommandLine.parser)`

#### `CommandLine.generate_issue_forms`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:L241-L253`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/command_line.py#L241-L253) (13 LOC)

```python
def generate_issue_forms(self, *, arguments: argparse.Namespace) -> ExitStatus
```

**Explanation:** Generate, or with `Option.CHECK` verify, the file of every issue form krrood
ships and the current directory declares.

**Parameters:**
- `arguments`: `argparse.Namespace` — The parsed command line.

**Returns:** `ExitStatus` — `ExitStatus.FAILURE` if a file was rewritten or is stale.

**Implementation Details:**
- Key calls: `self.generate_files`, `RepositoryIssueForms`, `Path.cwd`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:164 (CommandLine.parser)`

#### `CommandLine.print_issue_answer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:L255-L272`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/command_line.py#L255-L272) (18 LOC)

```python
def print_issue_answer(self, *, arguments: argparse.Namespace) -> ExitStatus
```

**Explanation:** Print the answer the issue body on standard input gives to the field the command
line names, of a form krrood ships or the current directory declares.

**Parameters:**
- `arguments`: `argparse.Namespace` — The parsed command line.

**Returns:** `ExitStatus` — `ExitStatus.FAILURE` if the issue leaves the field unanswered.

**Implementation Details:**
- Key calls: `sys.stdout.write`, `logger.error`, `form.find_answer`, `sys.stdin.read`, `form.find_text_area`, `RepositoryIssueForms(repository_root=Path.cwd()).find_form`, `RepositoryIssueForms`, `Path.cwd`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:172 (CommandLine.parser)`

#### `CommandLine.generate_files`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:L274-L303`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/command_line.py#L274-L303) (30 LOC)

```python
def generate_files(self, *, files: list[GeneratedFile], subcommand: Subcommand, only_check: bool) -> ExitStatus
```

**Explanation:** Shared executor for `agents-md`, `skills`, and `issue-forms`. In `only_check=True` mode, verifies every `GeneratedFile.is_current()`, logs actionable regeneration instructions for stale files, and returns `ExitStatus.FAILURE` if any are stale; otherwise writes changed files via `file.write()`, logs written paths, and returns `ExitStatus.FAILURE` if any file changed (matching pre-commit hook semantics).

**Contract (Docstring):** Write generated files, or only verify that they are current.

**Parameters:**
- `files`: `list[GeneratedFile]` — The files.
- `subcommand`: `Subcommand` — The subcommand that regenerates them, named when one is stale.
- `only_check`: `bool` — Whether to verify the files instead of writing them.

**Returns:** `ExitStatus` — `ExitStatus.FAILURE` if a file was rewritten or is stale.

**Implementation Details:**
- Key calls: `logger.info`, `file.write`, `file.is_current`, `logger.error`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:219 (CommandLine.generate_agents_instructions)`, `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:235 (CommandLine.generate_skill_instructions)`, `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:249 (CommandLine.generate_issue_forms)`

#### `CommandLine.check_files`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:L305-L336`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/command_line.py#L305-L336) (32 LOC)

```python
def check_files(self, *, arguments: argparse.Namespace) -> ExitStatus
```

**Explanation:** Executes `krrood check`: loads active checkers from `AgentsInstructions.from_repository(Path.cwd())`, determines the `ChangedLines` scope (`LinesChangedSince` for `--since`, `None` for `--all-lines`, or `StagedLines` by default) and target file list, filters out paths matched by `ExcludedFiles`, runs `CodeRulesCheck.violations()`, logs rendered violations, and returns `ExitStatus.FAILURE` if any are found.

**Contract (Docstring):** Report the code that breaks a rule a checker enforces, in the files named on the
command line or, with `Option.SINCE` and none named, in the files changed
since the revision. Files the repository excludes are left out.

**Parameters:**
- `arguments`: `argparse.Namespace` — The parsed command line.

**Returns:** `ExitStatus` — `ExitStatus.FAILURE` if any code breaks a rule.

**Implementation Details:**
- Key calls: `logger.error`, `violation.render`, `CodeRulesCheck(checkers=instructions.checkers, changed_lines=changed_lines).violations`, `CodeRulesCheck`, `excluded.excludes`, `ExcludedFiles.from_repository`, `LinesChangedSince`, `changed_lines.find_changed_files`, `StagedLines`, `AgentsInstructions.from_repository` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:193 (CommandLine.parser)`
