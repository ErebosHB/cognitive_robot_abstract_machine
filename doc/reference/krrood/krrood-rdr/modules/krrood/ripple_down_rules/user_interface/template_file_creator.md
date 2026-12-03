[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-rdr`)](../../../../README.md)

# Module `krrood.ripple_down_rules.user_interface.template_file_creator`

- **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py) (413 lines)
- **Package / Subpackage:** `krrood/krrood-rdr`
- **Definitions:** 1 classes, 3 top-level functions, 20 total functions/methods (19 active, 1 test-only, 0 unreferenced)

## Overview

Implements `TemplateFileCreator` and editor launch utilities (`is_port_in_use`, `detect_available_editor`, `start_code_server`) that materialize typed boilerplate Python files (`edit_code_here.py`) with auto-resolved imports, function signatures, and docstrings for expert rule editing. Opens the file in PyCharm, VS Code, code-server, or `$RDR_EDITOR_CMD`, reloads and executes the edited function via `load` / `load_from_source`, and cleans up spawned editor subprocesses in `__del__`.

> **Module docstring:** Writing a rule template file for an expert to edit, and opening it in an editor.

## Contents

- **Top-Level Functions:** [`detect_available_editor`](#detect_available_editor), [`is_port_in_use`](#is_port_in_use), [`start_code_server`](#start_code_server)
- **Classes:** [`TemplateFileCreator`](#class-templatefilecreator) (17 methods)

## Top-Level Functions

### `detect_available_editor`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:L32-L44`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py#L32-L44) (13 LOC)

```python
def detect_available_editor() -> Editor | None
```

**Explanation:** Detect the available editor on the system.

**Returns:** `Editor | None` — The first found editor that is available on the system.

**Implementation Details:**
- Key calls: `shutil.which`, `Editor.from_str`, `os.environ.get`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:114 (TemplateFileCreator.__init__)`

### `is_port_in_use`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:L47-L49`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py#L47-L49) (3 LOC)

```python
def is_port_in_use(port: int=8080) -> bool
```

**Explanation:** Probes whether a TCP server is already listening on `('localhost', port)` (default `8080`) using a temporary `AF_INET`/`SOCK_STREAM` socket `connect_ex` check; used by `TemplateFileCreator.open_file_in_editor` to detect a running `code-server` instance.

**Parameters:**
- `port`: `int` = `8080`

**Returns:** `bool`

**Implementation Details:**
- Key calls: `socket.socket`, `s.connect_ex`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:166 (TemplateFileCreator.open_file_in_editor)`

### `start_code_server`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:L52-L64`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py#L52-L64) (13 LOC)

```python
def start_code_server(workspace)
```

**Explanation:** Start the code-server in the given workspace.

**Parameters:**
- `workspace`

**Returns:** Returns `subprocess.Popen(['/bin/bash', filename, workspace], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)`.

**Implementation Details:**
- Key calls: `subprocess.Popen`, `print`, `os.system`, `os.path.join`, `os.path.dirname`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:173 (TemplateFileCreator.open_file_in_editor)`

## Classes

### Class `TemplateFileCreator`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:L70-L413`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py#L70-L413) | **Class references:** 5 prod, 12 test

A class to create a rule template file for a given case and prompt for the user to
edit it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `temp_file_path` | `str \| None` | `None` | The path to the temporary file that is created for the user to edit. |
| `port` | `int` | `int(os.environ.get('RDR_EDITOR_PORT', 8080))` | The port to use for the code-server. |
| `process` | `subprocess.Popen \| None` | `None` | The process of the code-server. |
| `all_code_lines` | `list[str] \| None` | `None` | The list of all code lines in the function in the temporary file. |

#### `TemplateFileCreator.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:L96-L119`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py#L96-L119) (24 LOC)

```python
def __init__(self, case_query: CaseQuery, prompt_for: PromptFor, code_to_modify: str | None=None, print_func: Callable[[str], None]=print)
```

**Explanation:** Configures a rule-template file generator for `(case_query, prompt_for)`: resolves `output_type`, `func_name`, `func_doc`, and `function_signature`, detects an installed IDE (`detect_available_editor`) and optional `RDR_EDITOR_CMD`/`RDR_EDITOR_WORKSPACE` environment overrides (falling back to the directory of `case_query.scope['__file__']`), and sets `self.temp_file_path` to `<workspace>/edit_code_here.py`.

**Parameters:**
- `case_query`: `CaseQuery`
- `prompt_for`: `PromptFor`
- `code_to_modify`: `str | None` = `None`
- `print_func`: `Callable[[str], None]` = `print`

**Implementation Details:**
- Mutates state: `self.case_query`, `self.code_to_modify`, `self.editor`, `self.editor_cmd`, `self.func_doc`, `self.func_name`, `self.function_signature`, `self.output_type`, `self.print_func`, `self.prompt_for` ...
- Key calls: `os.path.join`, `os.environ.get`, `os.path.dirname`, `detect_available_editor`, `self.get_function_signature`, `self.get_func_doc`, `self.get_func_name`, `self.get_output_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:31 (MyMagics.__init__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:115 (CustomInteractiveShell.__init__)`

#### `TemplateFileCreator.get_output_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:L121-L129`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py#L121-L129) (9 LOC)

```python
def get_output_type(self) -> list[type]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[type]` — The output type of the function as a list of types.

**Implementation Details:**
- Key calls: `make_list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:107 (TemplateFileCreator.__init__)`

#### `TemplateFileCreator.edit`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:L131-L141`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py#L131-L141) (11 LOC)

```python
def edit(self)
```

**Explanation:** Generates and opens a fresh boilerplate Python rule file in the configured editor. Prints an error and returns early if neither `self.editor` nor `self.editor_cmd` is available; otherwise calls `build_boilerplate_code()`, writes it via `write_to_file`, and launches the editor with `open_file_in_editor()`.

**Implementation Details:**
- Key calls: `self.open_file_in_editor`, `self.write_to_file`, `self.build_boilerplate_code`, `self.print_func`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:45 (MyMagics.edit)`

#### `TemplateFileCreator.open_file_in_editor`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:L143-L178`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py#L143-L178) (36 LOC)

```python
def open_file_in_editor(self, *, file_path: str | None=None)
```

**Explanation:** Launches the target rule file in whichever editor backend is configured: spawns `self.editor_cmd`, `pycharm --line <user_edit_line>`, `code`, or checks/starts `code-server` on `self.port` (printing the browser URL), and prints the edited `.py` file path.

**Contract (Docstring):** Open the file in the available editor.

**Parameters:**
- `file_path`: `str | None` = `None`

**Implementation Details:**
- Mutates state: `self.process`
- Key calls: `file_path.endswith`, `self.print_func`, `subprocess.Popen`, `str`, `subprocess.check_output`, `is_port_in_use`, `ValueError`, `start_code_server`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:141 (TemplateFileCreator.edit)`

#### `TemplateFileCreator.build_boilerplate_code`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:L180-L192`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py#L180-L192) (13 LOC)

```python
def build_boilerplate_code(self)
```

**Explanation:** Assembles the complete typed Python module string for expert rule editing: generates imports via `get_imports()`, ensures `function_signature` and `func_doc` are populated, inserts either indented `self.code_to_modify` or a `# Write your code here / pass` stub, records `self.user_edit_line` for cursor positioning, and returns the formatted source.

**Implementation Details:**
- Mutates state: `self.func_doc`, `self.function_signature`, `self.user_edit_line`
- Key calls: `imports.count`, `indent`, `dedent`, `self.get_func_doc`, `self.get_function_signature`, `self.get_imports`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:370 (AI.get_prompt_for_ai)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:471 (Human.convert_json_answer_to_python_answer)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:138 (TemplateFileCreator.edit)`

#### `TemplateFileCreator.get_function_signature`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:L194-L201`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py#L194-L201) (8 LOC)

```python
def get_function_signature(self) -> str
```

**Explanation:** Constructs the `def <func_name>(<func_args>) -> <output_type_hint>:` header string by lazily computing `self.func_name`, `self.get_output_type_hint()`, and `self.get_func_args()`.

**Returns:** `str`

**Implementation Details:**
- Mutates state: `self.func_name`
- Key calls: `self.get_func_args`, `self.get_output_type_hint`, `self.get_func_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:113 (TemplateFileCreator.__init__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:183 (TemplateFileCreator.build_boilerplate_code)`

#### `TemplateFileCreator.get_output_type_hint`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:L203-L212`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py#L203-L212) (10 LOC)

```python
def get_output_type_hint(self) -> str
```

**Explanation:** Implementation defined in source.

**Returns:** `str` — A string containing the output type hint for the function.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:199 (TemplateFileCreator.get_function_signature)`

#### `TemplateFileCreator.get_func_args`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:L214-L245`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py#L214-L245) (32 LOC)

```python
def get_func_args(self) -> str
```

**Explanation:** Builds the typed parameter list string for the template function signature. For function-backed queries (`case_query.is_function`), emits every case item except `attribute_name` annotated from `function_args_type_hints` (or runtime value/type via `stringify_type_hint`) followed by `, **kwargs`; for object cases, returns `'case: <CaseTypeName>'`.

**Returns:** `str` — A string containing the function arguments.

**Implementation Details:**
- Key calls: `self.case_query.case.items`, `stringify_type_hint`, `isinstance`, `type`, `', '.join`, `str`, `func_args.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:200 (TemplateFileCreator.get_function_signature)`

#### `TemplateFileCreator.write_to_file`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:L247-L258`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py#L247-L258) (12 LOC)

```python
def write_to_file(self, *, code: str)
```

**Explanation:** Writes generated boilerplate `code` to `self.temp_file_path` (creating a persistent `.py` `NamedTemporaryFile` inside `self.workspace` if `self.temp_file_path` is `None`).

**Parameters:**
- `code`: `str`

**Implementation Details:**
- Mutates state: `self.temp_file_path`
- Key calls: `tempfile.NamedTemporaryFile`, `tmp.write`, `tmp.flush`, `tmp.close`, `open`, `f.write`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:139 (TemplateFileCreator.edit)`
- Test references: `test/krrood_test/test_code_generation/test_module_generation.py:35 (test_module_generation)`

#### `TemplateFileCreator.get_imports`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:L260-L293`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py#L260-L293) (34 LOC)

```python
def get_imports(self) -> str
```

**Explanation:** Collects all types required by the template file's parameter annotations, return type hints (`Any`, `Union`, `List`), and `case_query.scope.values()`, and formats them into import lines via `get_imports_from_types(..., excluded_modules=['IPython.core.interactiveshell'])`.

**Returns:** `str` — A string containing the imports for the function.

**Implementation Details:**
- Key calls: `'\n'.join`, `get_imports_from_types`, `import_types.extend`, `list`, `self.case_query.scope.values`, `len`, `output_type_imports.append`, `self.case_query.case.items`, `get_types_to_import_from_type_hints`, `case_type_imports.extend` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:181 (TemplateFileCreator.build_boilerplate_code)`

#### `TemplateFileCreator.get_core_attribute_types`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:L296-L307`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py#L296-L307) (12 LOC)

```python
@staticmethod
def get_core_attribute_types(*, case_query: CaseQuery) -> list[type]
```

**Explanation:** Get the core attribute types of the case query.

**Parameters:**
- `case_query`: `CaseQuery`

**Returns:** `list[type]` — A list of core attribute types.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:313 (TemplateFileCreator.get_func_doc)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:332 (TemplateFileCreator.get_func_name)`

#### `TemplateFileCreator.get_func_doc`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:L309-L320`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py#L309-L320) (12 LOC)

```python
def get_func_doc(self) -> str | None
```

**Explanation:** Implementation defined in source.

**Returns:** `str | None` — A string containing the function docstring.

**Implementation Details:**
- Key calls: `' or '.join`, `map`, `self.get_core_attribute_types`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:112 (TemplateFileCreator.__init__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:185 (TemplateFileCreator.build_boilerplate_code)`

#### `TemplateFileCreator.get_func_name`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:L323-L337`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py#L323-L337) (15 LOC)

```python
@staticmethod
def get_func_name(*, prompt_for, case_query) -> str | None
```

**Explanation:** Static naming helper that derives a deterministic snake_case function name for a template or converted answer: prefixes `'conditions_for_'` for `PromptFor.Conditions`, appends the sanitized `case_query.name`, and for non-function queries appends `'_of_type_<Type1>_or_<Type2>'` from `get_core_attribute_types`.

**Parameters:**
- `prompt_for`
- `case_query`

**Returns:** `str | None`

**Implementation Details:**
- Key calls: `str_to_snake_case`, `case_name.replace`, `TemplateFileCreator.get_core_attribute_types`, `'_or_'.join`, `case_query.name.replace`, `prompt_for.value.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 10)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:109 (TemplateFileCreator.__init__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:196 (TemplateFileCreator.get_function_signature)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_template_file_creator.py:28 (test_func_name_with_one_type)`, `test/krrood_test/test_ripple_down_rules/test_template_file_creator.py:33 (test_func_name_with_one_type)`, `test/krrood_test/test_ripple_down_rules/test_template_file_creator.py:49 (test_func_name_with_two_type)`, `test/krrood_test/test_ripple_down_rules/test_template_file_creator.py:57 (test_func_name_with_two_type)`, `test/krrood_test/test_ripple_down_rules/test_template_file_creator.py:76 (test_func_name_with_not_needed_types)` (+5 more)

#### `TemplateFileCreator.case_type`

- **Kind:** `cached_property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:L340-L347`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py#L340-L347) (8 LOC)

```python
@cached_property
def case_type(self) -> type
```

**Explanation:** Get the type of the case object in the current scope.

**Returns:** `type` — The type of the case object.

**Implementation Details:**
- Key calls: `isinstance`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:244 (TemplateFileCreator.get_func_args)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:278 (TemplateFileCreator.get_imports)`

#### `TemplateFileCreator.load`

- **Kind:** `staticmethod` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:L350-L374`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py#L350-L374) (25 LOC)

```python
@staticmethod
def load(*, file_path: str, func_name: str, print_func: Callable=print) -> FunctionData
```

**Explanation:** Static helper that reads the edited Python file at `file_path` (returning `(None, None)` with an error message if `file_path` is empty) and delegates parsing and execution to `TemplateFileCreator.load_from_source`. Currently exercised in tests (`TEST_ONLY`) and via `%load`.

**Contract (Docstring):** Load the function from the given file path.

**Parameters:**
- `file_path`: `str` — The path to the file to load.
- `func_name`: `str` — The name of the function to load.
- `print_func`: `Callable` = `print` — The function to use for printing messages.

**Returns:** `FunctionData` — A tuple containing the function source code and the function object as a dictionary with the function name as the key and the function object as the value.

**Implementation Details:**
- Key calls: `TemplateFileCreator.load_from_source`, `open`, `f.read`, `print_func`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_ripple_down_rules/test_template_file_creator.py:140 (test_load)`

#### `TemplateFileCreator.load_from_source`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:L377-L404`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py#L377-L404) (28 LOC)

```python
@staticmethod
def load_from_source(*, source: str, func_name: str, print_func: Callable=print)
```

**Explanation:** Parses `source` with `ast.parse`, locates the `ast.FunctionDef` matching `func_name`, builds its import `scope` via `get_scope_from_imports`, executes `source` with `exec(source, scope, exec_globals)`, extracts the function's source lines via `extract_function_source`, and returns `(all_code_lines, updates)` containing the imports and compiled `user_function` (or `(None, None)` if not found).

**Parameters:**
- `source`: `str`
- `func_name`: `str`
- `print_func`: `Callable` = `print`

**Implementation Details:**
- Key calls: `extract_function_source`, `next`, `print_func`, `isinstance`, `get_scope_from_imports`, `updates.update`, `exec`, `ast.parse`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:372 (TemplateFileCreator.load)`

#### `TemplateFileCreator.__del__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:L406-L413`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py#L406-L413) (8 LOC)

```python
def __del__(self)
```

**Explanation:** Finalizer that gracefully terminates and reaps any spawned `code-server` background `self.process` if it is still running when the `TemplateFileCreator` is garbage-collected.

**Implementation Details:**
- Key calls: `hasattr`, `self.process.poll`, `self.process.terminate`, `self.process.wait`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
