[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../../README.md)

# Module `krrood.development_tools.agents.ruff_rules`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py) (570 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 8 classes, 0 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Wraps Ruff's binary (`ruff.find_ruff_bin()`) behind `RuffRuleChecker`, `RuffRule` (40+ typed Ruff lint codes), `RuffSetting` (TOML overrides banning `typing`, `Protocol`, relative imports, `unittest.TestCase`, and enforcing `from __future__ import annotations`), `RuffDiagnostic`, and `CheckedModules` (`EVERY_MODULE`, `TESTS`, `OUTSIDE_TESTS` via `PytestPathPattern`).

> **Module docstring:** Finds the code that breaks a rule that lint rules of ruff enforce.

## Contents

- **Classes:** [`RuffRule`](#class-ruffrule) (0 methods), [`RuffSetting`](#class-ruffsetting) (0 methods), [`RuffCheckArgument`](#class-ruffcheckargument) (0 methods), [`RuffDiagnosticKey`](#class-ruffdiagnostickey) (0 methods), [`RuffDiagnostic`](#class-ruffdiagnostic) (1 methods), [`PytestPathPattern`](#class-pytestpathpattern) (1 methods), [`CheckedModules`](#class-checkedmodules) (1 methods), [`RuffRuleChecker`](#class-ruffrulechecker) (2 methods)

## Classes

### Class `RuffRule`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py:L24-L228`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py#L24-L228) | **Bases:** `StrEnum` | **Class references:** 47 prod, 8 test

The lint rules of ruff that rules build on, named as ruff names them and valued with
their codes.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RuffSetting`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py:L231-L278`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py#L231-L278) | **Bases:** `StrEnum` | **Class references:** 11 prod, 3 test

The settings lint rules are run with, each a TOML key-value pair of ruff's
configuration.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RuffCheckArgument`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py:L281-L338`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py#L281-L338) | **Bases:** `StrEnum` | **Class references:** 10 prod, 0 test

The command line arguments ruff checks a file with, besides
`krrood.development_tools.formatting.RuffArgument.ISOLATED`.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RuffDiagnosticKey`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py:L341-L369`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py#L341-L369) | **Bases:** `StrEnum` | **Class references:** 4 prod, 0 test

The keys read from a finding in ruff's JSON output.

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `RuffDiagnostic`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py:L373-L409`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py#L373-L409) | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 2 prod, 0 test

One finding ruff reports in a file.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `rule_code` | `str \| None` | *(required)* | The code of the lint rule the code breaks; none for a syntax error. |
| `message` | `str` | *(required)* | What is wrong, in ruff's words. |
| `first_line` | `int` | *(required)* | The first line of the offending code, counting from one. |
| `last_line` | `int` | *(required)* | The last line of the offending code, counting from one. |

#### `RuffDiagnostic.from_json`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py:L399-L409`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py#L399-L409) (11 LOC)

```python
@classmethod
def from_json(cls, *, data: dict[str, Any]) -> RuffDiagnostic
```

**Explanation:** Deserializes and reconstructs an instance from a JSON dictionary payload.

**Parameters:**
- `data`: `dict[str, Any]` — One finding of ruff's JSON output.

**Returns:** `RuffDiagnostic` — The finding it describes.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py:569 (RuffRuleChecker.find_diagnostics)`

### Class `PytestPathPattern`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py:L415-L460`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py#L415-L460) | **Bases:** `StrEnum` | **Class references:** 1 prod, 4 test

The patterns of directory and file names that mark a module as part of a test suite:
the usual test directories and the files pytest collects.

#### `PytestPathPattern.is_test_module`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py:L447-L460`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py#L447-L460) (14 LOC)

```python
@classmethod
def is_test_module(cls, *, path: Path) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `path`: `Path` — A Python source file.

**Returns:** `bool` — Whether a directory or file name on its path below the working directory matches one of the patterns.

**Implementation Details:**
- Key calls: `any`, `fnmatchcase`, `absolute_path.is_relative_to`, `absolute_path.relative_to`, `Path.cwd`, `path.resolve`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py:490 (CheckedModules.includes)`
- Test references: `test/krrood_test/test_development_tools/test_ruff_rules.py:108 (test_a_path_in_a_test_suite_is_a_test_module)`, `test/krrood_test/test_development_tools/test_ruff_rules.py:127 (test_a_path_outside_a_test_suite_is_no_test_module)`, `test/krrood_test/test_development_tools/test_ruff_rules.py:142 (test_directories_above_the_working_directory_do_not_mark_a_test)`

### Class `CheckedModules`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py:L463-L492`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py#L463-L492) | **Bases:** `Enum` | **Class references:** 10 prod, 4 test

The modules a rule covers.

#### `CheckedModules.includes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py:L483-L492`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py#L483-L492) (10 LOC)

```python
def includes(self, *, path: Path) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `path`: `Path` — A Python source file.

**Returns:** `bool` — Whether the rule covers it.

**Implementation Details:**
- Key calls: `PytestPathPattern.is_test_module`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py:522 (RuffRuleChecker.violations)`

### Class `RuffRuleChecker`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py:L499-L570`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py#L499-L570) | **Bases:** `CodeRuleChecker` | **Decorators:** `@dataclass(kw_only=True, frozen=True)` | **Class references:** 22 prod, 8 test

Finds the code breaking any of `lint_rules`, in the modules `modules`
covers.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `lint_rules` | `tuple[RuffRule, ...]` | *(required)* | The lint rules that together enforce the rule. |
| `settings` | `tuple[RuffSetting, ...]` | `()` | The settings the lint rules are run with. |
| `modules` | `CheckedModules` | `CheckedModules.EVERY_MODULE` | The modules the rule covers. |

#### `RuffRuleChecker.violations`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py:L521-L532`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py#L521-L532) (12 LOC)

```python
@override
def violations(self, *, path: Path) -> Iterator[CodeRuleViolation]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `path`: `Path` — A Python source file.

**Returns:** `Iterator[CodeRuleViolation]` — Every place in it that breaks the rule.

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `self.find_diagnostics`, `CodeRuleViolation`, `self.modules.includes`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.development_tools.agents.checker.CodeRuleChecker.violations) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.development_tools.agents.checker.CodeRuleChecker.violations`
- Test references: `test/krrood_test/test_development_tools/test_ruff_rules.py:85 (reported_lines)`, `test/krrood_test/test_development_tools/test_ruff_rules.py:177 (test_a_violation_names_the_lint_rule_ruff_reports)`, `test/krrood_test/test_development_tools/test_ruff_rules.py:262 (test_a_failing_ruff_run_raises)`

#### `RuffRuleChecker.find_diagnostics`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py:L534-L570`](../../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py#L534-L570) (37 LOC)

```python
def find_diagnostics(self, *, path: Path) -> list[RuffDiagnostic]
```

**Explanation:** Executes the installed Ruff binary (`ruff.find_ruff_bin()`) in isolated, cacheless JSON mode (`ruff check --isolated --no-cache --exit-zero --output-format json --target-version py310 --select <rules>`) along with any `--config` `self.settings` against `path`. Raises `RuffCheckFailed` if Ruff exits non-zero (indicating a tool error rather than lint findings) and deserializes stdout JSON entries into `RuffDiagnostic` instances.

**Parameters:**
- `path`: `Path` — A Python source file.

**Returns:** `list[RuffDiagnostic]` — What ruff finds in it with `lint_rules` and `settings`, ignoring every configuration file.

**Implementation Details:**
- Key calls: `RuffDiagnostic.from_json`, `json.loads`, `RuffCheckFailed`, `subprocess.run`, `find_ruff_bin`, `','.join`, `str`
- Raises: `RuffCheckFailed` (If ruff exits with an error.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/agents/ruff_rules.py:524 (RuffRuleChecker.violations)`
