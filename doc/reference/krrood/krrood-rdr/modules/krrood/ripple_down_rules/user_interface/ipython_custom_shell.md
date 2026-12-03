[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-rdr`)](../../../../README.md)

# Module `krrood.ripple_down_rules.user_interface.ipython_custom_shell`

- **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py) (220 lines)
- **Package / Subpackage:** `krrood/krrood-rdr`
- **Definitions:** 3 classes, 0 top-level functions, 12 total functions/methods (6 active, 1 test-only, 5 unreferenced)

## Overview

Implements the embedded interactive IPython expert shell (`IPythonShell`, `CustomInteractiveShell`, and `MyMagics`) used by `UserPrompt` during human knowledge acquisition. Overrides `run_cell` to intercept `return` statements and extract minimal code dependencies via `extract_dependencies`, registers `%edit`, `%load`, `%current_value`, `%show_rule_tree`, and `%help` line magics, and guards non-TTY execution with `NonInteractiveTerminalError`.

## Contents

- **Classes:** [`MyMagics`](#class-mymagics) (6 methods), [`CustomInteractiveShell`](#class-custominteractiveshell) (2 methods), [`IPythonShell`](#class-ipythonshell) (4 methods)

## Classes

### Class `MyMagics`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:L23-L103`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py#L23-L103) | **Bases:** `Magics` | **Decorators:** `@magics_class` | **Class references:** 1 prod, 0 test

#### `MyMagics.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:L24-L38`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py#L24-L38) (15 LOC)

```python
def __init__(self, shell, code_to_modify: str | None=None, prompt_for: PromptFor | None=None, case_query: CaseQuery | None=None)
```

**Explanation:** Initializes the IPython magic container attached to `CustomInteractiveShell`, storing `case_query`, instantiating a `TemplateFileCreator` bound to `(case_query, prompt_for, code_to_modify)`, and setting `all_code_lines = None`, `edited = False`, and `loaded = False`.

**Parameters:**
- `shell`
- `code_to_modify`: `str | None` = `None`
- `prompt_for`: `PromptFor | None` = `None`
- `case_query`: `CaseQuery | None` = `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.all_code_lines`, `self.case_query`, `self.edited`, `self.loaded`, `self.rule_editor`
- Key calls: `TemplateFileCreator`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:115 (CustomInteractiveShell.__init__)`

#### `MyMagics.edit`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:L41-L46`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py#L41-L46) (6 LOC)

```python
@line_magic
def edit(self, *, line)
```

**Explanation:** IPython `%edit` line magic handler invoked interactively by human experts. On first invocation calls `self.rule_editor.edit()` to generate and open the typed template file and sets `self.edited = True`; on subsequent calls re-opens the existing template file via `self.rule_editor.open_file_in_editor()`. Flagged unreferenced statically because IPython dispatches magics dynamically by name.

**Parameters:**
- `line`

**Implementation Details:**
- Mutates state: `self.edited`
- Key calls: `self.rule_editor.open_file_in_editor`, `self.rule_editor.edit`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MyMagics.load`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:L49-L57`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py#L49-L57) (9 LOC)

```python
@line_magic
def load(self, *, line)
```

**Explanation:** IPython `%load` line magic handler that parses and executes the edited template file via `self.rule_editor.load(...)`, captures `self.all_code_lines`, merges the loaded function and its imported symbols into both `self.shell.user_ns` and `self.case_query.scope`, and sets `self.loaded = True`. Flagged unreferenced statically due to dynamic IPython magic dispatch.

**Parameters:**
- `line`

**Implementation Details:**
- Mutates state: `self.loaded`
- Key calls: `self.case_query.scope.update`, `self.shell.user_ns.update`, `self.rule_editor.load`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MyMagics.current_value`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:L60-L67`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py#L60-L67) (8 LOC)

```python
@line_magic
def current_value(self, *, line)
```

**Explanation:** Display the current value of the attribute of the case.

**Parameters:**
- `line`

**Implementation Details:**
- Key calls: `print`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MyMagics.show_rule_tree`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:L70-L82`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py#L70-L82) (13 LOC)

```python
@line_magic
def show_rule_tree(self, *, line)
```

**Explanation:** Display the rule tree for the current case query.

**Parameters:**
- `line`

**Implementation Details:**
- Key calls: `self.case_query.render_rule_tree`, `print`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MyMagics.help`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:L85-L103`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py#L85-L103) (19 LOC)

```python
@line_magic
def help(self, *, line)
```

**Explanation:** Display help information for the Ipython shell.

**Parameters:**
- `line`

**Implementation Details:**
- Key calls: `print`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `CustomInteractiveShell`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:L106-L141`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py#L106-L141) | **Bases:** `InteractiveShellEmbed` | **Class references:** 2 prod, 0 test

#### `CustomInteractiveShell.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:L107-L123`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py#L107-L123) (17 LOC)

```python
def __init__(self, code_to_modify: str | None=None, prompt_for: PromptFor | None=None, case_query: CaseQuery | None=None, **kwargs)
```

**Explanation:** Initializes the embedded `InteractiveShellEmbed` subclass with `user_ns=case_query.scope`, instantiates and registers `MyMagics` (`%edit`, `%load`, `%current_value`, `%show_rule_tree`, `%help`), and initializes `self.all_lines = []` to record executed cells for dependency extraction.

**Parameters:**
- `code_to_modify`: `str | None` = `None`
- `prompt_for`: `PromptFor | None` = `None`
- `case_query`: `CaseQuery | None` = `None`
- `**kwargs`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.all_lines`, `self.my_magics`
- Key calls: `self.register_magics`, `MyMagics`, `super().__init__`, `super`, `kwargs.update`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:31 (MyMagics.__init__)`

#### `CustomInteractiveShell.run_cell`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:L125-L141`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py#L125-L141) (17 LOC)

```python
def run_cell(self, raw_cell: str, **kwargs)
```

**Explanation:** Override the run_cell method to capture return statements.

**Parameters:**
- `raw_cell`: `str`
- `**kwargs`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.all_lines`
- Key calls: `self.all_lines.append`, `super().run_cell`, `super`, `contains_return_statement`, `self.history_manager.store_inputs`, `self.ask_exit`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_ripple_down_rules/test_user_interface/test_ipython.py:26 (IpythonShell.run_cell)`

### Class `IPythonShell`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:L144-L220`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py#L144-L220) | **Class references:** 5 prod, 3 test

Create an embedded Ipython shell that can be used to prompt the user for input.

#### `IPythonShell.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:L149-L172`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py#L149-L172) (24 LOC)

```python
def __init__(self, header: str | None=None, prompt_for: PromptFor | None=None, case_query: CaseQuery | None=None, code_to_modify: str | None=None)
```

**Explanation:** Initialize the Ipython shell with the given scope and header.

**Parameters:**
- `header`: `str | None` = `None` — The header to display when the shell is started.
- `prompt_for`: `PromptFor | None` = `None` — The type of information to ask the user about.
- `case_query`: `CaseQuery | None` = `None` — The case query which contains the case and the attribute to ask about.
- `code_to_modify`: `str | None` = `None` — The code to modify. If given, will be used as a start for user to modify.

**Implementation Details:**
- Mutates state: `self.all_code_lines`, `self.case_query`, `self.code_to_modify`, `self.header`, `self.prompt_for`, `self.shell`, `self.user_input`
- Key calls: `self._init_shell`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:31 (MyMagics.__init__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:115 (CustomInteractiveShell.__init__)`

#### `IPythonShell._init_shell`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:L174-L186`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py#L174-L186) (13 LOC)

```python
def _init_shell(self)
```

**Explanation:** Initialize the Ipython shell with a custom configuration.

**Returns:** Returns `shell`.

**Implementation Details:**
- Key calls: `CustomInteractiveShell`, `Config`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:171 (IPythonShell.__init__)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_user_interface/test_ipython.py:37 (IpythonShellManager.__init__)`

#### `IPythonShell.run`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:L188-L199`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py#L188-L199) (12 LOC)

```python
def run(self)
```

**Explanation:** Run the embedded shell once and capture the resulting user input.

**Implementation Details:**
- Key calls: `self.update_user_input_from_code_lines`, `self.shell`, `sys.stdin.isatty`, `NonInteractiveTerminalError`
- Raises: `NonInteractiveTerminalError` (if stdin is not attached to an interactive terminal, since the embedded shell would then have no way to prompt for input.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py:246 (UserPrompt.start_shell_and_get_user_input)`

#### `IPythonShell.update_user_input_from_code_lines`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:L201-L220`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py#L201-L220) (20 LOC)

```python
def update_user_input_from_code_lines(self)
```

**Explanation:** Update the user input from the code lines captured in the shell.

**Implementation Details:**
- Mutates state: `self.all_code_lines`, `self.user_input`
- Key calls: `self.shell.all_lines[-1].replace('return', '').strip`, `self.shell.all_lines[-1].replace`, `extract_dependencies`, `len`, `self.all_code_lines[0].strip`, `encapsulate_code_lines_into_a_function`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:199 (IPythonShell.run)`
