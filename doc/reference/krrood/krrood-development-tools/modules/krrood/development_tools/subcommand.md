[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-development-tools`)](../../../README.md)

# Module `krrood.development_tools.subcommand`

- **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/subcommand.py`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/subcommand.py) (60 lines)
- **Package / Subpackage:** `krrood/krrood-development-tools`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Defines the `Subcommand` `StrEnum` listing all six `krrood` CLI subcommands (`format`, `agents-md`, `skills`, `issue-forms`, `issue-answer`, `check`), along with `program_name` (`"krrood"`) and the formatted `invocation` property.

> **Module docstring:** The names of the `krrood` subcommands.

## Contents

- **Classes:** [`Subcommand`](#class-subcommand) (2 methods)

## Classes

### Class `Subcommand`

**Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/subcommand.py:L12-L60`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/subcommand.py#L12-L60) | **Bases:** `StrEnum` | **Class references:** 18 prod, 38 test

The subcommands of `krrood`.

#### `Subcommand.program_name`

- **Kind:** `classproperty` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/subcommand.py:L49-L53`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/subcommand.py#L49-L53) (5 LOC)

```python
@classproperty
def program_name(cls) -> str
```

**Explanation:** The name the `krrood` command is invoked by.

**Returns:** `str` — Returns `'krrood'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 0)
- Intra-package callers: `krrood/krrood-development-tools/src/krrood/development_tools/command_line.py:99 (CommandLine)`, `krrood/krrood-development-tools/src/krrood/development_tools/subcommand.py:60 (Subcommand.invocation)`

#### `Subcommand.invocation`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-development-tools/src/krrood/development_tools/subcommand.py:L56-L60`](../../../../../../../krrood/krrood-development-tools/src/krrood/development_tools/subcommand.py#L56-L60) (5 LOC)

```python
@property
def invocation(self) -> str
```

**Explanation:** The command line running this subcommand.

**Returns:** `str` — Returns `f'{Subcommand.program_name} {self}'`.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 4, tests: 4)
- Polymorphic/dynamic production references: `krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:98 (AgentsInstructions.text)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:132 (SkillInstructions.text)`, `krrood/krrood-development-tools/src/krrood/development_tools/agents/instructions.py:131 (SkillInstructions.text)`, `krrood/krrood-development-tools/src/krrood/development_tools/issue_forms/issue_form_files.py:77 (IssueFormFile.text)`
- Test references: `test/krrood_test/test_development_tools/test_agents_instructions.py:79 (test_the_file_lists_the_rules_of_its_sections_under_their_headings)`, `test/krrood_test/test_development_tools/test_issue_form_files.py:90 (test_the_file_lists_the_text_areas_in_the_order_given)`, `test/krrood_test/test_development_tools/test_issue_form_files.py:104 (test_the_file_of_a_form_without_an_issue_type_sets_no_type)`, `test/krrood_test/test_development_tools/test_skill_instructions.py:82 (test_the_file_lists_the_introduction_then_the_sections_in_the_order_given)`
