[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-core`)](../../../README.md)

# Module `krrood.source_analysis.source_extraction`

- **Source:** [`krrood/krrood-core/src/krrood/source_analysis/source_extraction.py`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/source_extraction.py) (389 lines)
- **Package / Subpackage:** `krrood/krrood-core`
- **Definitions:** 3 classes, 9 top-level functions, 11 total functions/methods (10 active, 1 test-only, 0 unreferenced)

## Overview

Provides AST-based extraction of import statements (`extract_imports_from` with library exclusion and optional relative-to-absolute resolution) and top-level function or class source blocks (`extract_function_source`, `extract_class_source`, returning `ExtractedSource` collections of `ExtractedDefinition` and `LineSpan` dataclasses). Used by code-generation, rule-acquisition, and documentation/testing workflows that inspect or copy Python definitions from disk or in-memory source.

> **Module docstring:** Utilities for extracting source code from Python modules, files, and ASTs.

These functions extract function/class source code and parse import statements.

## Contents

- **Top-Level Functions:** [`extract_imports_from`](#extract_imports_from), [`_resolve_import_tree`](#_resolve_import_tree), [`_collect_imports_from_tree`](#_collect_imports_from_tree), [`_collect_plain_import`](#_collect_plain_import), [`_collect_from_import`](#_collect_from_import), [`_format_import_lines`](#_format_import_lines), [`extract_function_source`](#extract_function_source), [`extract_class_source`](#extract_class_source), [`_extract_definitions`](#_extract_definitions)
- **Classes:** [`LineSpan`](#class-linespan) (0 methods), [`ExtractedDefinition`](#class-extracteddefinition) (1 methods), [`ExtractedSource`](#class-extractedsource) (1 methods)

## Top-Level Functions

### `extract_imports_from`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/source_extraction.py:L105-L132`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/source_extraction.py#L105-L132) (28 LOC)

```python
def extract_imports_from(module: types.ModuleType | None=None, file_path: str | None=None, source: str | None=None, ast_tree: ast.AST | None=None, exclude_libraries: list[str] | None=None, convert_relative_to_absolute: bool=False) -> list[str]
```

**Explanation:** Orchestrates AST-based import extraction from a live `module`, `file_path`, `source` string, or `ast_tree`, delegating to `_resolve_import_tree`, `_collect_imports_from_tree`, and `_format_import_lines` to produce a deduplicated, sorted list of `import ...` and `from ... import ...` lines. Supports filtering out modules listed in `exclude_libraries` and rewriting relative `from` imports into absolute paths when `convert_relative_to_absolute=True` (currently exercised in `TEST_ONLY` suites).

**Contract (Docstring):** Extract import statements from a module, source, file path, or AST.

**Parameters:**
- `module`: `types.ModuleType | None` = `None` — The module to extract imports from.
- `file_path`: `str | None` = `None` — The file path to extract imports from.
- `source`: `str | None` = `None` — The source code to extract imports from.
- `ast_tree`: `ast.AST | None` = `None` — The ast tree to extract imports from.
- `exclude_libraries`: `list[str] | None` = `None` — A list of libraries to exclude from the imports.
- `convert_relative_to_absolute`: `bool` = `False` — Whether to convert relative imports to absolute.

**Returns:** `list[str]` — A sorted list of import-line strings.

**Implementation Details:**
- Key calls: `_format_import_lines`, `_collect_imports_from_tree`, `_resolve_import_tree`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (14 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 14)
- Test references: `test/krrood_test/test_source_analysis/test_source_extraction.py:130 (TestExtractImportsFromSource.test_missing_source_raises)`, `test/krrood_test/test_source_analysis/test_source_extraction.py:133 (TestExtractImportsFromSource.test_extracts_plain_import)`, `test/krrood_test/test_source_analysis/test_source_extraction.py:137 (TestExtractImportsFromSource.test_extracts_plain_import_with_alias)`, `test/krrood_test/test_source_analysis/test_source_extraction.py:141 (TestExtractImportsFromSource.test_extracts_from_import)`, `test/krrood_test/test_source_analysis/test_source_extraction.py:145 (TestExtractImportsFromSource.test_extracts_from_import_with_alias)` (+9 more)

### `_resolve_import_tree`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/source_extraction.py:L135-L173`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/source_extraction.py#L135-L173) (39 LOC)

```python
def _resolve_import_tree(module: types.ModuleType | None, file_path: str | None, source: str | None, ast_tree: ast.AST | None, convert_relative_to_absolute: bool) -> tuple[ast.AST, str | None]
```

**Explanation:** Normalizes the flexible input sources accepted by `extract_imports_from` into an `(ast.AST, current_module_name)` tuple. Raises `NoSourceDataToParseImportsFrom` if all inputs are `None`, reads source via `inspect.getsource(module)` or `open(file_path)` to anchor `current_module_name`, and raises `ModuleNotFoundForConvertingImportsToAbsolute` if `convert_relative_to_absolute=True` is requested without a module or file path to anchor relative dots.

**Contract (Docstring):** Resolve the AST to walk and the enclosing module name for relative-import
conversion.

**Parameters:**
- `module`: `types.ModuleType | None` — The module to extract imports from.
- `file_path`: `str | None` — The file path to extract imports from.
- `source`: `str | None` — The source code to extract imports from.
- `ast_tree`: `ast.AST | None` — The ast tree to extract imports from.
- `convert_relative_to_absolute`: `bool` — Whether relative imports will be converted to absolute, which requires a module or file to anchor them to.

**Returns:** `tuple[ast.AST, str | None]` — The AST to walk, and the enclosing module name (if resolvable).

**Implementation Details:**
- Key calls: `ast.parse`, `inspect.getsource`, `open`, `f.read`, `os.path.splitext`, `os.path.basename`, `ModuleNotFoundForConvertingImportsToAbsolute`, `NoSourceDataToParseImportsFrom`
- Raises: `ModuleNotFoundForConvertingImportsToAbsolute` (If asked to convert relative imports to absolute without a module or file to anchor them to.); `NoSourceDataToParseImportsFrom` (If no module, file, source, or AST is given.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/source_analysis/source_extraction.py:126 (extract_imports_from)`

### `_collect_imports_from_tree`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/source_extraction.py:L176-L208`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/source_extraction.py#L176-L208) (33 LOC)

```python
def _collect_imports_from_tree(tree: ast.AST, exclude_libraries: list[str], convert_relative_to_absolute: bool, current_module_name: str | None) -> tuple[set[str], dict[str, set[str]]]
```

**Explanation:** Walks every node in `tree` using `ast.walk(tree)` and partitions `ast.Import` statements (via `_collect_plain_import`) and `ast.ImportFrom` statements (via `_collect_from_import`) into a set of plain module specs and a `defaultdict(set)` mapping `from`-module strings to imported names while honoring `exclude_libraries` and relative-import conversion.

**Contract (Docstring):** Walk *tree* and collect plain (`import x`) and `from`-imports separately.

**Parameters:**
- `tree`: `ast.AST` — The AST to walk.
- `exclude_libraries`: `list[str]` — Module names to exclude from the result.
- `convert_relative_to_absolute`: `bool` — Whether to resolve relative `from`-imports to their absolute module name.
- `current_module_name`: `str | None` — The enclosing module name relative imports resolve against.

**Returns:** `tuple[set[str], dict[str, set[str]]]` — The plain-imported module names, and a mapping of `from`-module name to the names imported from it.

**Implementation Details:**
- Key calls: `ast.walk`, `isinstance`, `_collect_plain_import`, `_collect_from_import`, `defaultdict`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/source_analysis/source_extraction.py:129 (extract_imports_from)`

### `_collect_plain_import`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/source_extraction.py:L211-L228`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/source_extraction.py#L211-L228) (18 LOC)

```python
def _collect_plain_import(node: ast.Import, exclude_libraries: list[str], import_modules: set[str]) -> None
```

**Explanation:** Add the module names of an `import x` statement to *import_modules*.

**Parameters:**
- `node`: `ast.Import` — The `import` AST node.
- `exclude_libraries`: `list[str]` — Module names to skip.
- `import_modules`: `set[str]` — The set of collected plain-import module names, updated in place.

**Returns:** `None`

**Implementation Details:**
- Key calls: `import_modules.add`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/source_analysis/source_extraction.py:199 (_collect_imports_from_tree)`

### `_collect_from_import`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/source_extraction.py:L231-L260`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/source_extraction.py#L231-L260) (30 LOC)

```python
def _collect_from_import(node: ast.ImportFrom, exclude_libraries: list[str], convert_relative_to_absolute: bool, current_module_name: str | None, from_imports: dict[str, set[str]]) -> None
```

**Explanation:** Processes one `ast.ImportFrom` AST node, skipping modules present in `exclude_libraries`, reconstructing leading relative dots (`"." * node.level`), optionally resolving relative modules to absolute dotted names via `importlib.util.resolve_name(full_module, current_module_name)`, and recording each imported symbol (preserving `as <alias>` suffixes) into `from_imports[full_module]`.

**Contract (Docstring):** Add the names of a `from x import y` statement to *from_imports*, keyed by module.

**Parameters:**
- `node`: `ast.ImportFrom` — The `from ... import` AST node.
- `exclude_libraries`: `list[str]` — Module names to skip.
- `convert_relative_to_absolute`: `bool` — Whether to resolve a relative *node.module* to its absolute module name.
- `current_module_name`: `str | None` — The enclosing module name relative imports resolve against.
- `from_imports`: `dict[str, set[str]]` — The collected `from`-module to imported-names mapping, updated in place.

**Returns:** `None`

**Implementation Details:**
- Key calls: `from_imports[full_module].add`, `resolve_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/source_analysis/source_extraction.py:201 (_collect_imports_from_tree)`

### `_format_import_lines`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/source_extraction.py:L263-L281`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/source_extraction.py#L263-L281) (19 LOC)

```python
def _format_import_lines(import_modules: set[str], from_imports: dict[str, set[str]]) -> list[str]
```

**Explanation:** Render collected import data as sorted `import`/``from ...

import`` line strings.

**Parameters:**
- `import_modules`: `set[str]` — The plain-imported module names.
- `from_imports`: `dict[str, set[str]]` — The `from`-module name to imported-names mapping.

**Returns:** `list[str]` — A sorted list of import-line strings.

**Implementation Details:**
- Key calls: `sorted`, `from_imports.items`, `', '.join`, `result.add`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/source_analysis/source_extraction.py:132 (extract_imports_from)`

### `extract_function_source`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/source_extraction.py:L288-L309`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/source_extraction.py#L288-L309) (22 LOC)

```python
def extract_function_source(names: list[str], file_path: str | None=None, source: str | None=None, include_signature: bool=True) -> ExtractedSource
```

**Explanation:** Extract the source code of functions from a file and/or source string.

**Parameters:**
- `names`: `list[str]` — The names of the functions to extract; empty extracts all.
- `file_path`: `str | None` = `None` — The path to the file to read the source from.
- `source`: `str | None` = `None` — The source code to extract from, when no file is given.
- `include_signature`: `bool` = `True` — Whether to include the function signature.

**Returns:** `ExtractedSource` — The extracted function definitions.

**Implementation Details:**
- Key calls: `_extract_definitions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 8)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:244 (CallableExpression.update_user_input_from_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:267 (Expert._load_answers_from_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1051 (RDRWithCodeWriter.update_from_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:393 (TemplateFileCreator.load_from_source)`
- Test references: `test/krrood_test/test_source_analysis/test_source_extraction.py:36 (TestExtractFunctionSource.test_extracts_named_function)`, `test/krrood_test/test_source_analysis/test_source_extraction.py:47 (TestExtractFunctionSource.test_extracts_all_when_names_empty)`, `test/krrood_test/test_source_analysis/test_source_extraction.py:53 (TestExtractFunctionSource.test_does_not_extract_classes)`, `test/krrood_test/test_source_analysis/test_source_extraction.py:59 (TestExtractFunctionSource.test_line_span_is_reported)`, `test/krrood_test/test_source_analysis/test_source_extraction.py:67 (TestExtractFunctionSource.test_exclude_signature)` (+3 more)

### `extract_class_source`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/source_extraction.py:L312-L333`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/source_extraction.py#L312-L333) (22 LOC)

```python
def extract_class_source(names: list[str], file_path: str | None=None, source: str | None=None, include_signature: bool=True) -> ExtractedSource
```

**Explanation:** Extract the source code of classes from a file and/or source string.

**Parameters:**
- `names`: `list[str]` — The names of the classes to extract; empty extracts all.
- `file_path`: `str | None` = `None` — The path to the file to read the source from.
- `source`: `str | None` = `None` — The source code to extract from, when no file is given.
- `include_signature`: `bool` = `True` — Whether to include the class signature.

**Returns:** `ExtractedSource` — The extracted class definitions.

**Implementation Details:**
- Key calls: `_extract_definitions`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:327 (AI.get_output_type_class_source.get_class_source)`
- Test references: `test/krrood_test/test_source_analysis/test_source_extraction.py:106 (TestExtractClassSource.test_extracts_named_class)`, `test/krrood_test/test_source_analysis/test_source_extraction.py:117 (TestExtractClassSource.test_does_not_extract_functions)`

### `_extract_definitions`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/source_extraction.py:L336-L389`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/source_extraction.py#L336-L389) (54 LOC)

```python
def _extract_definitions(definition_type: type[ast.AST], names: list[str], file_path: str | None, source: str | None, include_signature: bool) -> ExtractedSource
```

**Explanation:** Shared implementation for `extract_function_source` and `extract_class_source` that validates `file_path`/`source` (raising `SourceDataNotProvided` if both are absent), parses top-level `tree.body` nodes matching `definition_type` (`ast.FunctionDef` or `ast.ClassDef`), slices `lines[node.lineno - 1 : node.end_lineno]` (dropping the first header line when `include_signature=False`), and packs each match into an `ExtractedDefinition` with its `LineSpan`. Stops early once all requested `names` are found and logs a warning listing any requested names that were not present.

**Contract (Docstring):** Walk the top-level AST and collect definitions of *definition_type*.

**Parameters:**
- `definition_type`: `type[ast.AST]` — The AST node type to collect (function or class).
- `names`: `list[str]` — The names to collect; empty collects every matching node.
- `file_path`: `str | None` — The file to read the source from, when *source* is absent.
- `source`: `str | None` — The source code to walk.
- `include_signature`: `bool` — Whether to include the definition signature.

**Returns:** `ExtractedSource` — The extracted definitions in source order.

**Implementation Details:**
- Key calls: `len`, `logger.warning`, `set`, `isinstance`, `extracted.definitions.append`, `ExtractedDefinition`, `LineSpan`, `ExtractedSource`, `ast.parse`, `source.splitlines` (+3 more)
- Raises: `SourceDataNotProvided` (If neither a file path nor source is given.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-core/src/krrood/source_analysis/source_extraction.py:303 (extract_function_source)`, `krrood/krrood-core/src/krrood/source_analysis/source_extraction.py:327 (extract_class_source)`

## Classes

### Class `LineSpan`

**Source:** [`krrood/krrood-core/src/krrood/source_analysis/source_extraction.py:L31-L44`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/source_extraction.py#L31-L44) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

The inclusive start and end line numbers of a definition in its source.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `start_line` | `int` | *(required)* | The one-based line number where the definition begins. |
| `end_line` | `int` | *(required)* | The one-based line number where the definition ends. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `ExtractedDefinition`

**Source:** [`krrood/krrood-core/src/krrood/source_analysis/source_extraction.py:L48-L73`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/source_extraction.py#L48-L73) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 0 test

A single function or class definition extracted from source code.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | *(required)* | The name of the extracted definition. |
| `lines` | `list[str]` | *(required)* | The lines of source code the definition occupies, in file order. |
| `line_span` | `LineSpan` | *(required)* | The start/end line numbers the definition occupies in its source. |

#### `ExtractedDefinition.source`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/source_extraction.py:L69-L73`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/source_extraction.py#L69-L73) (5 LOC)

```python
@property
def source(self) -> str
```

**Explanation:** Read-only property joining `self.lines` with `"\n"` into a single multi-line source string representing the extracted function or class definition.

**Contract (Docstring):** The definition source, joined into a single newline-separated string.

**Returns:** `str`

**Implementation Details:**
- Key calls: `'\n'.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (12 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 59, tests: 13)
- Polymorphic/dynamic production references: `.claude/skills/cram-live-session/scripts/perform_cells.py:174 (perform_code)`, `cognitive_robot_abstract_machine/exceptions.py:117 (UnknownORMBuildChoiceError.error_message)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:150 (Association.get_original_source_instance_given_this_relation_source_instance)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:148 (Association.get_original_source_instance_given_this_relation_source_instance)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:176 (Association.__hash__)`, `krrood/krrood-core/src/krrood/class_diagrams/class_diagram.py:263 (AssociationThroughRoleTaker.__hash__)` (+53 more)
- Test references: `test/krrood_test/test_class_diagram/test_class_diagram.py:37 (test_class_diagram_visualization)`, `test/krrood_test/test_class_diagram/test_class_diagram.py:48 (test_class_diagram_visualization)`, `test/krrood_test/test_class_diagram/test_class_diagram.py:64 (test_class_diagram_visualization)`, `test/krrood_test/test_class_diagram/test_class_diagram.py:109 (test_create_nodes_for_specialized_generic)`, `test/krrood_test/test_class_diagram/test_class_diagram.py:116 (test_create_nodes_for_specialized_generic)` (+8 more)

### Class `ExtractedSource`

**Source:** [`krrood/krrood-core/src/krrood/source_analysis/source_extraction.py:L77-L98`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/source_extraction.py#L77-L98) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 0 test

The definitions extracted from a piece of Python source code.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `definitions` | `list[ExtractedDefinition]` | `field(default_factory=list)` | The extracted definitions, in the order they appear in the source. |

#### `ExtractedSource.source_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-core/src/krrood/source_analysis/source_extraction.py:L87-L98`](../../../../../../../krrood/krrood-core/src/krrood/source_analysis/source_extraction.py#L87-L98) (12 LOC)

```python
def source_of(self, *, name: str) -> str
```

**Explanation:** Return the extracted source of the definition named *name*, joined into a single
string.

**Parameters:**
- `name`: `str` — The definition name to look up.

**Returns:** `str` — Returns `definition.source`.

**Implementation Details:**
- Key calls: `KeyError`
- Raises: `KeyError` (If no extracted definition carries that name.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:327 (AI.get_output_type_class_source.get_class_source)`
- Test references: `test/krrood_test/test_source_analysis/test_source_extraction.py:42 (TestExtractFunctionSource.test_extracts_named_function)`, `test/krrood_test/test_source_analysis/test_source_extraction.py:72 (TestExtractFunctionSource.test_exclude_signature)`, `test/krrood_test/test_source_analysis/test_source_extraction.py:75 (TestExtractFunctionSource.test_exclude_signature)`, `test/krrood_test/test_source_analysis/test_source_extraction.py:91 (TestExtractFunctionSource.test_extracts_from_source_string)`, `test/krrood_test/test_source_analysis/test_source_extraction.py:112 (TestExtractClassSource.test_extracts_named_class)`
