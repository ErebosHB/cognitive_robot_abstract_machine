[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-rdr`)](../../../../README.md)

# Module `krrood.ripple_down_rules.user_interface.prompt`

- **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py) (248 lines)
- **Package / Subpackage:** `krrood/krrood-rdr`
- **Definitions:** 1 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Implements `UserPrompt`, which serializes terminal interaction behind a `shell_lock` and orchestrates prompting a human expert through `IPythonShell` (`prompt_user_for_expression`, `prompt_user_about_case`, `prompt_user_input_and_parse_to_expression`). Compiles and trial-executes each candidate `CallableExpression` against the current case in a retry loop until it succeeds, and also formats prompts for the `AI` expert via `build_prompt_str_for_ai`.

## Contents

- **Classes:** [`UserPrompt`](#class-userprompt) (7 methods)

## Classes

### Class `UserPrompt`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py:L23-L248`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py#L23-L248) | **Class references:** 3 prod, 2 test

A class to handle user prompts for the RDR.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `shell_lock` | `Lock` | `Lock()` |  |

#### `UserPrompt.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py:L32-L36`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py#L32-L36) (5 LOC)

```python
def __init__(self, prompt_user: bool=True)
```

**Explanation:** Initialize the UserPrompt class.

**Parameters:**
- `prompt_user`: `bool` = `True`

**Implementation Details:**
- Mutates state: `self.print_func`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `UserPrompt.prompt_user_for_expression`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py:L38-L109`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py#L38-L109) (72 LOC)

```python
def prompt_user_for_expression(self, *, case_query: CaseQuery, prompt_for: PromptFor, prompt_str: str | None=None) -> tuple[str | None, CallableExpression | None]
```

**Explanation:** Thread-safe (`self.shell_lock`) interactive prompting loop that acquires a validated `CallableExpression` from a human expert for `case_query` and `prompt_for`. Repeatedly invokes `prompt_user_about_case`, handles `None` (exiting on optional conclusions or re-prompting on mandatory conditions) and `'exit'`/`'quit'`, compiles `CallableExpression`, trial-executes `callable_expression(case_query.case)` catching runtime exceptions, warns once on empty results so the user can edit or confirm, and returns `(user_input, callable_expression)`.

**Contract (Docstring):** Prompt the user for an executable python expression to the given case query.

**Parameters:**
- `case_query`: `CaseQuery` — The case query to prompt the user for.
- `prompt_for`: `PromptFor` — The type of information ask user about.
- `prompt_str`: `str | None` = `None` — The prompt string to display to the user.

**Returns:** `tuple[str | None, CallableExpression | None]` — A callable expression that takes a case and executes user expression on it.

**Implementation Details:**
- Key calls: `self.prompt_user_about_case`, `self.print_func`, `'\n'.join`, `user_input.split`, `CallableExpression`, `callable_expression`, `len`, `make_list`, `logging.error`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:437 (Human._get_conditions)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:517 (Human.ask_for_conclusion)`

#### `UserPrompt.prompt_user_about_case`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py:L111-L154`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py#L111-L154) (44 LOC)

```python
def prompt_user_about_case(self, *, case_query: CaseQuery, prompt_for: PromptFor, prompt_str: str | None=None, code_to_modify: str | None=None) -> tuple[str | None, AST | None]
```

**Explanation:** Prepares an `IPythonShell` session for a single prompting attempt: injects `'case': case_query.case` into `case_query.scope`, builds the colored header banner via `construct_prompt_str_for_shell`, instantiates `IPythonShell` with optional `code_to_modify`, and delegates execution and AST parsing to `prompt_user_input_and_parse_to_expression`.

**Contract (Docstring):** Prompt the user for input.

**Parameters:**
- `case_query`: `CaseQuery` — The case query to prompt the user for.
- `prompt_for`: `PromptFor` — The type of information the user should provide for the given case.
- `prompt_str`: `str | None` = `None` — The prompt string to display to the user.
- `code_to_modify`: `str | None` = `None` — The code to modify. If given will be used as a start for user to modify.

**Returns:** `tuple[str | None, AST | None]` — The user input, and the executable expression that was parsed from the user input.

**Implementation Details:**
- Key calls: `logger.debug`, `self.prompt_user_input_and_parse_to_expression`, `IPythonShell`, `self.construct_prompt_str_for_shell`, `prompt_for_str.replace`, `case_query.scope.update`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py:59 (UserPrompt.prompt_user_for_expression)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_user_interface/test_prompt.py:32 (TestPrompt.test_prompt)`

#### `UserPrompt.build_prompt_str_for_ai`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py:L156-L173`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py#L156-L173) (18 LOC)

```python
def build_prompt_str_for_ai(self, *, case_query: CaseQuery, prompt_for: PromptFor, initial_prompt_str: str | None=None) -> str
```

**Explanation:** Formats the prompt header passed to the `AI` expert by combining optional `initial_prompt_str`, the conclusion-or-conditions instruction naming `case_query.name`, and `case_query.current_value_str`.

**Parameters:**
- `case_query`: `CaseQuery`
- `prompt_for`: `PromptFor`
- `initial_prompt_str`: `str | None` = `None`

**Returns:** `str`

**Implementation Details:**
- Key calls: `prompt_for_str.replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:372 (AI.get_prompt_for_ai)`

#### `UserPrompt.construct_prompt_str_for_shell`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py:L175-L200`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py#L175-L200) (26 LOC)

```python
def construct_prompt_str_for_shell(self, *, case_query: CaseQuery, prompt_for: PromptFor, prompt_str: str | None=None) -> str
```

**Explanation:** Enriches a terminal prompt string with `case_query.current_value_str`, inline `return ...` / `%edit` usage examples when `prompt_for == PromptFor.Conditions`, and a footer reminding the user to type `%help`.

**Contract (Docstring):** Construct the prompt string for the shell.

**Parameters:**
- `case_query`: `CaseQuery` — The case query to prompt the user for.
- `prompt_for`: `PromptFor` — The type of information the user should provide for the given case.
- `prompt_str`: `str | None` = `None` — The prompt string to display to the user.

**Returns:** `str`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py:141 (UserPrompt.prompt_user_about_case)`

#### `UserPrompt.prompt_user_input_and_parse_to_expression`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py:L202-L232`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py#L202-L232) (31 LOC)

```python
def prompt_user_input_and_parse_to_expression(self, *, shell: IPythonShell | None=None, user_input: str | None=None) -> tuple[str | None, ast.AST | None]
```

**Explanation:** Loop that captures raw Python source from `start_shell_and_get_user_input` (unless `user_input` is already provided), exits early on `None`/`'exit'`/`'quit'`, optionally syntax-highlights captured input with Pygments at `DEBUG` log level, parses it via `parse_string_to_expression`, and retries on syntax errors after printing the error.

**Contract (Docstring):** Prompt the user for input.

**Parameters:**
- `shell`: `IPythonShell | None` = `None` — The Ipython shell to use for prompting the user.
- `user_input`: `str | None` = `None` — The user input to use. If given, the user input will be used instead of prompting the user.

**Returns:** `tuple[str | None, ast.AST | None]` — The user input and the AST tree.

**Implementation Details:**
- Key calls: `self.start_shell_and_get_user_input`, `self.print_func`, `highlight`, `PythonLexer`, `TerminalFormatter`, `parse_string_to_expression`, `logging.error`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py:150 (UserPrompt.prompt_user_about_case)`

#### `UserPrompt.start_shell_and_get_user_input`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py:L234-L248`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py#L234-L248) (15 LOC)

```python
def start_shell_and_get_user_input(self, *, shell: IPythonShell | None=None) -> str | None
```

**Explanation:** Start the shell and get user input.

**Parameters:**
- `shell`: `IPythonShell | None` = `None` — The Ipython shell to use for prompting the user.

**Returns:** `str | None` — The user input.

**Implementation Details:**
- Key calls: `shell.run`, `hasattr`, `IPythonShell`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py:215 (UserPrompt.prompt_user_input_and_parse_to_expression)`
