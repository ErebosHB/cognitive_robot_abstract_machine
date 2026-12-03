[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-code-generation`)](../../../README.md)

# Module `krrood.code_generation.imports`

- **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/imports.py`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/imports.py) (203 lines)
- **Package / Subpackage:** `krrood/krrood-code-generation`
- **Definitions:** 1 classes, 4 top-level functions, 4 total functions/methods (4 active, 0 test-only, 0 unreferenced)

## Overview

Provides callable annotation validation (`validate_annotations`), callable import discovery (`ImportData` and `generate_import_statement_for_callable`), and grouped type-import generation (`get_type_names_per_module_from_types` and `get_imports_from_types`) with filtering for builtins/private modules, `typing` to `typing_extensions` remapping, nested class stem aliases, and optional relative import resolution.

> **Module docstring:** Import-line generation and inspection of callables for code generation.

## Contents

- **Top-Level Functions:** [`generate_import_statement_for_callable`](#generate_import_statement_for_callable), [`validate_annotations`](#validate_annotations), [`get_type_names_per_module_from_types`](#get_type_names_per_module_from_types), [`get_imports_from_types`](#get_imports_from_types)
- **Classes:** [`ImportData`](#class-importdata) (0 methods)

## Top-Level Functions

### `generate_import_statement_for_callable`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/imports.py:L43-L80`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/imports.py#L43-L80) (38 LOC)

```python
def generate_import_statement_for_callable(function: Callable) -> ImportData
```

**Explanation:** Inspects `function.__module__` and `function.__qualname__` to construct an `ImportData` pairing a `from ... import ...` line with the post-import `access_expression`. When the penultimate qualname segment is a valid identifier without `<` (indicating a class method rather than a local function), it imports the enclosing class and yields `ClassName.func_name`; otherwise it imports the function directly by `__name__`.

**Contract (Docstring):** Return the `ImportData` for *function*.

Module-level function `distance` in `my.module`::

    ImportData("from my.module import distance", "distance")

Method `MyClass.distance` in `my.module`::

    ImportData("from my.module import MyClass", "MyClass.distance")

**Parameters:**
- `function`: `Callable` — The callable to generate an import for.

**Returns:** `ImportData` — An `ImportData` bundling the `from … import …` line and the name expression used to reference the callable after that import.

**Implementation Details:**
- Key calls: `ImportData`, `parent_segment.isidentifier`, `len`, `qualified_name.split`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 10)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/function_case.py:160 (FunctionCaseGenerator.generate)`
- Test references: `test/krrood_test/test_code_generation/test_imports.py:75 (TestGenerateCallableImportModuleLevel.test_returns_import_data)`, `test/krrood_test/test_code_generation/test_imports.py:86 (TestGenerateCallableImportModuleLevel.test_import_line_is_from_import)`, `test/krrood_test/test_code_generation/test_imports.py:97 (TestGenerateCallableImportModuleLevel.test_import_line_contains_module)`, `test/krrood_test/test_code_generation/test_imports.py:108 (TestGenerateCallableImportModuleLevel.test_import_line_contains_function_name)`, `test/krrood_test/test_code_generation/test_imports.py:119 (TestGenerateCallableImportModuleLevel.test_access_expression_is_bare_name)` (+5 more)

### `validate_annotations`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/imports.py:L83-L102`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/imports.py#L83-L102) (20 LOC)

```python
def validate_annotations(function: Callable) -> None
```

**Explanation:** Raise `FunctionMissingAnnotationsError` if any required annotation is absent.

Unannotated `self` and `cls` parameters are silently excluded.

**Parameters:**
- `function`: `Callable`

**Returns:** `None`

**Implementation Details:**
- Key calls: `FunctionMissingAnnotationsError`, `signature.parameters.items`, `inspect.signature`
- Raises: `FunctionMissingAnnotationsError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/function_case.py:156 (FunctionCaseGenerator.generate)`

### `get_type_names_per_module_from_types`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/imports.py:L109-L155`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/imports.py#L109-L155) (47 LOC)

```python
def get_type_names_per_module_from_types(type_objects: Iterable[type], excluded_names: list[str] | None=None, excluded_modules: list[str] | None=None) -> dict[str, list[str]]
```

**Explanation:** Groups an iterable of types, typing constructs, callables, or instances into a `defaultdict(list)` mapping module names to qualified symbol names. It remaps `NoneType` to `types` and `typing` to `typing_extensions`, extracts callable locations via `get_function_import_data`, and skips `None`, `builtins`, private modules starting with `_`, `sys.builtin_module_names`, `<...>` pseudo-modules, `site-packages` path segments, and any caller-specified `excluded_modules` or `excluded_names`.

**Contract (Docstring):** Get a dictionary of type names grouped by module.

**Parameters:**
- `type_objects`: `Iterable[type]` — A list of type objects to format.
- `excluded_names`: `list[str] | None` = `None` — A list of names to exclude from the imports.
- `excluded_modules`: `list[str] | None` = `None` — A list of modules to exclude from the imports.

**Returns:** `dict[str, list[str]]` — A dictionary of type names grouped by module.

**Implementation Details:**
- Key calls: `isinstance`, `is_typing_type`, `callable`, `get_function_import_data`, `hasattr`, `type`, `module_name.startswith`, `module_name.split`, `module_to_types[module_name].append`, `defaultdict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/imports.py:175 (get_imports_from_types)`

### `get_imports_from_types`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/imports.py:L158-L203`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/imports.py#L158-L203) (46 LOC)

```python
def get_imports_from_types(type_objects: Iterable[type], target_file_path: str | None=None, package_name: str | None=None, excluded_names: list[str] | None=None, excluded_modules: list[str] | None=None) -> list[str]
```

**Explanation:** Converts an iterable of `type_objects` into sorted `from <module> import <names>` source lines by calling `get_type_names_per_module_from_types`. For nested classes containing `.` in their qualname, it imports the top-level enclosing class and appends a stem alias assignment (`Inner = Outer.Inner`), and when `target_file_path` and `package_name` match the module, rewrites the module path to a relative import via `get_relative_import`.

**Contract (Docstring):** Format import lines from type objects.

**Parameters:**
- `type_objects`: `Iterable[type]` — A list of type objects to format.
- `target_file_path`: `str | None` = `None` — The file path to which the imports should be relative.
- `package_name`: `str | None` = `None` — The name of the package to use for relative imports.
- `excluded_names`: `list[str] | None` = `None` — A list of names to exclude from the imports.
- `excluded_modules`: `list[str] | None` = `None` — A list of modules to exclude from the imports.

**Returns:** `list[str]` — A list of formatted import lines.

**Implementation Details:**
- Key calls: `lines.extend`, `module_to_types.items`, `set`, `'.'.join`, `name.split`, `filtered_names.add`, `stem_imports.append`, `', '.join`, `sorted`, `get_relative_import` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 0, tests: 5)
- Intra-package callers: `krrood/krrood-code-generation/src/krrood/code_generation/function_case.py:166 (FunctionCaseGenerator.generate)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:171 (RippleDownRulesSerializer.rule_authoring_import)`, `krrood/krrood-eql/src/krrood/entity_query_language/rdr/serialization.py:296 (RippleDownRulesSerializer._render_type_imports)`, `krrood/krrood-eql/src/krrood/entity_query_language/testing/result_generation.py:136 (VerbalizationResultGenerator.generate)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1182 (RDRWithCodeWriter._write_to_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1183 (RDRWithCodeWriter._write_to_python)` (+3 more)
- Test references: `test/krrood_test/test_code_generation/test_imports.py:191 (TestGetImportsFromTypes.test_builtin_types_excluded)`, `test/krrood_test/test_code_generation/test_imports.py:200 (TestGetImportsFromTypes.test_typing_types_grouped)`, `test/krrood_test/test_code_generation/test_imports.py:218 (TestGetImportsFromTypes.test_custom_types)`, `test/krrood_test/test_code_generation/test_imports.py:226 (TestGetImportsFromTypes.test_empty_input)`, `test/krrood_test/test_code_generation/test_imports.py:241 (TestGetImportsFromTypes.test_excluded_modules)`

## Classes

### Class `ImportData`

**Source:** [`krrood/krrood-code-generation/src/krrood/code_generation/imports.py:L27-L40`](../../../../../../../krrood/krrood-code-generation/src/krrood/code_generation/imports.py#L27-L40) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 2 prod, 2 test

Import data required to reference a symbol from generated source.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `import_line` | `str` | *(required)* | The `from … import …` statement that makes the symbol available. |
| `access_expression` | `str` | *(required)* | The name expression used to reference the symbol after the import. |

*No methods defined directly on this class (pure data/enum/marker class).*
