[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-rdr`)](../../../README.md)

# Module `krrood.ripple_down_rules.utils`

- **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py) (1812 lines)
- **Package / Subpackage:** `krrood/krrood-rdr`
- **Definitions:** 3 classes, 61 top-level functions, 80 total functions/methods (66 active, 1 test-only, 13 unreferenced)

## Overview

Large shared utility library (1,812 LOC) supporting all RDR subsystems: collection normalization (`make_set`—heavily called cross-package by `semantic_digital_twin`'s generated `world_semantic_annotations_mcrdr`—`make_list`, `flatten_list`, `filter_data`), AST dependency slicing (`extract_dependencies`, `get_names_used`) and code encapsulation, type-hint resolution and dynamic module reloading, ORM/dataclass case copying (`copy_case`, `copy_orm_instance`) and tabular rendering (`table_rows_as_str`, `row_to_dict`), and Graphviz/NetworkX tree export (`FilteredDotExporter`, `render_tree`, `draw_tree`).

> **Module docstring:** Helpers shared by the ripple down rules classifiers.

## Contents

- **Top-Level Functions:** [`filter_data`](#filter_data), [`fill_in_missing_kwargs`](#fill_in_missing_kwargs), [`get_and_import_python_modules_in_a_package`](#get_and_import_python_modules_in_a_package), [`get_and_import_python_module`](#get_and_import_python_module), [`are_results_subclass_of_types`](#are_results_subclass_of_types), [`get_origin_type_of_function_output`](#get_origin_type_of_function_output), [`get_arg_type_of_function_output`](#get_arg_type_of_function_output), [`get_imports_from_scope`](#get_imports_from_scope), [`encapsulate_user_input`](#encapsulate_user_input), [`build_user_input_from_conclusion`](#build_user_input_from_conclusion), [`update_case_in_case_query`](#update_case_in_case_query), [`is_value_conflicting`](#is_value_conflicting), [`have_common_types`](#have_common_types), [`calculate_precision_and_recall`](#calculate_precision_and_recall), [`ask_llm`](#ask_llm), [`get_case_attribute_type`](#get_case_attribute_type), [`contains_return_statement`](#contains_return_statement), [`get_names_used`](#get_names_used), [`extract_dependencies`](#extract_dependencies), [`typing_to_python_type`](#typing_to_python_type), [`capture_variable_assignment`](#capture_variable_assignment), [`get_func_rdr_model_path`](#get_func_rdr_model_path), [`get_func_rdr_model_name`](#get_func_rdr_model_name), [`get_file_that_ends_with`](#get_file_that_ends_with), [`get_function_return_type`](#get_function_return_type), [`get_type_from_type_hint`](#get_type_from_type_hint), [`get_class_file_path`](#get_class_file_path), [`get_function_representation`](#get_function_representation), [`get_method_args_as_dict`](#get_method_args_as_dict), [`get_method_class_if_exists`](#get_method_class_if_exists), [`flatten_list`](#flatten_list), [`make_list`](#make_list), [`is_iterable`](#is_iterable), [`get_type_from_string`](#get_type_from_string), [`get_full_class_name`](#get_full_class_name), [`recursive_subclasses`](#recursive_subclasses), [`_pickle_thread`](#_pickle_thread), [`copy_case`](#copy_case), [`copy_orm_instance`](#copy_orm_instance), [`copy_orm_instance_with_relationships`](#copy_orm_instance_with_relationships), [`get_value_type_from_type_hint`](#get_value_type_from_type_hint), [`get_hint_for_attribute`](#get_hint_for_attribute), [`get_origin_and_args_from_type_hint`](#get_origin_and_args_from_type_hint), [`table_rows_as_str`](#table_rows_as_str), [`row_to_dict`](#row_to_dict), [`dataclass_to_dict`](#dataclass_to_dict), [`get_attribute_name`](#get_attribute_name), [`get_attribute_by_type`](#get_attribute_by_type), [`get_attribute_name_from_value`](#get_attribute_name_from_value), [`get_attribute_values_transitively`](#get_attribute_values_transitively), [`can_be_a_set`](#can_be_a_set), [`get_all_subclasses`](#get_all_subclasses), [`make_tuple`](#make_tuple), [`make_set`](#make_set), [`make_value_or_raise_error`](#make_value_or_raise_error), [`tree_to_graph`](#tree_to_graph), [`get_unique_node_names_func`](#get_unique_node_names_func), [`edge_attr_setter`](#edge_attr_setter), [`render_tree`](#render_tree), [`draw_tree`](#draw_tree), [`encapsulate_code_lines_into_a_function`](#encapsulate_code_lines_into_a_function)
- **Classes:** [`IDGenerator`](#class-idgenerator) (1 methods), [`_pickle_thread.<locals>.DummyThread`](#class-_pickle_threadlocalsdummythread) (0 methods), [`FilteredDotExporter`](#class-filtereddotexporter) (14 methods)

## Top-Level Functions

### `filter_data`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L109-L123`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L109-L123) (15 LOC)

```python
def filter_data(data, selected_indices)
```

**Explanation:** Generator that yields items from an iterable `data` at sorted `selected_indices` in a single streaming pass using `itertools.islice`, skipping duplicate indices via `encountered_indices` and stopping cleanly on `StopIteration`. Currently unreferenced.

**Parameters:**
- `data`
- `selected_indices`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `encountered_indices.add`, `itertools.islice`, `next`, `set`, `iter`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `fill_in_missing_kwargs`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L126-L142`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L126-L142) (17 LOC)

```python
def fill_in_missing_kwargs(func: Callable, **kwargs) -> dict[str, Any]
```

**Explanation:** Fill in missing kwargs with kwargs from the function signature.

**Parameters:**
- `func`: `Callable` — The function object.
- `**kwargs` — The kwargs to complete.

**Returns:** `dict[str, Any]` — The complete kwargs.

**Implementation Details:**
- Key calls: `inspect.signature(func).parameters.items`, `inspect.signature`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:168 (RDRDecorator.decorator.wrapper)`

### `get_and_import_python_modules_in_a_package`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L145-L172`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L145-L172) (28 LOC)

```python
def get_and_import_python_modules_in_a_package(file_paths: list[str], parent_package_name: str | None=None) -> list[ModuleType | None]
```

**Explanation:** Dynamically imports and reloads a list of sibling `.py` files (`file_paths`, e.g., generated RDR main and `_defs` modules). Adds the parent directory to `sys.path` via `make_path_importable`, computes dotted import paths via `get_import_path_from_path`, imports every existing file with `importlib.import_module`, and calls `importlib.reload` on each loaded module so edits take effect immediately.

**Parameters:**
- `file_paths`: `list[str]` — The paths to the python files to import.
- `parent_package_name`: `str | None` = `None` — The name of the parent package to use for relative imports.

**Returns:** `list[ModuleType | None]` — The imported modules.

**Implementation Details:**
- Key calls: `importlib.reload`, `os.path.exists`, `importlib.import_module`, `enumerate`, `Path(file_path).name.replace`, `Path`, `get_import_path_from_path`, `make_path_importable`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1134 (RDRWithCodeWriter.get_and_import_model_python_modules)`

### `get_and_import_python_module`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L175-L196`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L175-L196) (22 LOC)

```python
def get_and_import_python_module(python_file_path: str, package_import_path: str | None=None, parent_package_name: str | None=None) -> ModuleType
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `python_file_path`: `str` — The path to the python file to import.
- `package_import_path`: `str | None` = `None` — The import path of the package that contains the python file.
- `parent_package_name`: `str | None` = `None` — The name of the parent package to use for relative imports.

**Returns:** `ModuleType` — The imported module.

**Implementation Details:**
- Key calls: `importlib.reload`, `importlib.import_module`, `Path(python_file_path).name.replace`, `Path`, `make_path_importable`, `get_import_path_from_path`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:2013 (GeneralRDR.update_from_python)`

### `are_results_subclass_of_types`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L199-L210`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L199-L210) (12 LOC)

```python
def are_results_subclass_of_types(result_types: list[Any], types_: list[type]) -> bool
```

**Explanation:** Check if all results are subclasses of the given types.

**Parameters:**
- `result_types`: `list[Any]` — The list of result types to check.
- `types_`: `list[type]` — The list of types to check against.

**Returns:** `bool` — True if all results are subclasses of the given types, False otherwise.

**Implementation Details:**
- Key calls: `any`, `issubclass`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:199 (CallableExpression.__call__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1536 (MultiClassRDR._classify)`

### `get_origin_type_of_function_output`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L213-L234`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L213-L234) (22 LOC)

```python
def get_origin_type_of_function_output(func: Callable) -> type | None
```

**Explanation:** Get the origin type of a function return type.

**Parameters:**
- `func`: `Callable` — The function object.

**Returns:** `type | None` — Returns `origin_type`.

**Implementation Details:**
- Key calls: `get_type_from_type_hint`, `get_origin`, `get_type_hints`, `inspect.signature`, `any`, `return_annotation.startswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:171 (RDRDecorator.decorator.wrapper)`

### `get_arg_type_of_function_output`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L237-L273`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L237-L273) (37 LOC)

```python
def get_arg_type_of_function_output(func: Callable, output_type: type, *func_args, package_name: str | None=None)
```

**Explanation:** Resolves a declared `output_type` annotation on decorated function `func` into a concrete Python `type`. Maps `typing_extensions.Self` to the owning class via `get_method_class_if_exists`, resolves string forward references against `func.__globals__`, `sys.modules[package_name]`, or dotted `importlib.import_module` paths (raising `ValueError` on failure), and returns concrete type objects unchanged.

**Parameters:**
- `func`: `Callable`
- `output_type`: `type`
- `*func_args`
- `package_name`: `str | None` = `None`

**Implementation Details:**
- Key calls: `len`, `get_method_class_if_exists`, `ValueError`, `type`, `'.'.join`, `output_type.split`, `importlib.import_module`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:261 (RDRDecorator.parse_output_type)`

### `get_imports_from_scope`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L276-L283`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L276-L283) (8 LOC)

```python
def get_imports_from_scope(scope: dict[str, Any]) -> list[str]
```

**Explanation:** Get the imports from the given scope.

**Parameters:**
- `scope`: `dict[str, Any]` — The scope to get the imports from.

**Returns:** `list[str]` — The imports as a string.

**Implementation Details:**
- Key calls: `get_imports_from_types`, `list`, `scope.values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:262 (CallableExpression.write_to_python_file)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:208 (Expert._save_to_python)`

### `encapsulate_user_input`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L286-L315`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L286-L315) (30 LOC)

```python
def encapsulate_user_input(user_input: str, func_signature: str, func_doc: str | None=None) -> str
```

**Explanation:** Wraps a bare expert expression or multi-line statement block `user_input` inside `func_signature` (and optional `func_doc`) if the function name is not already present. Automatically prepends `return ` to single-line expressions lacking `return`/`yield`, indents multi-line bodies containing `return`/`yield`, and raises `ValueError` for multi-line snippets with no return or yield statement.

**Contract (Docstring):** Encapsulate the user input string with a function definition.

**Parameters:**
- `user_input`: `str` — The user input string.
- `func_signature`: `str` — The function signature to use for encapsulation.
- `func_doc`: `str | None` = `None` — The function docstring to use for encapsulation.

**Returns:** `str` — The encapsulated user input string.

**Implementation Details:**
- Key calls: `any`, `ValueError`, `user_input.split`, `cl.split`, `'\n    '.join`, `func_signature.split('(')[0].strip`, `func_signature.split`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:146 (CallableExpression.__init__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:289 (CallableExpression.user_input)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:361 (parse_string_to_expression)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1792 (encapsulate_code_lines_into_a_function)`

### `build_user_input_from_conclusion`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L318-L346`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L318-L346) (29 LOC)

```python
def build_user_input_from_conclusion(conclusion: Any) -> str
```

**Explanation:** Converts a concrete Python `conclusion` value or callable into Python source code suitable for `CallableExpression`. Extracts and unparses the AST body of a `Callable` via `inspect.getsource`, formats `set`, `list`, and `tuple` literals recursively using `value_to_source`, and serializes scalar/object values directly with `value_to_source`.

**Contract (Docstring):** Build a user input string from the conclusion.

**Parameters:**
- `conclusion`: `Any` — The conclusion to use for the callable expression.

**Returns:** `str` — The user input string.

**Implementation Details:**
- Key calls: `isinstance`, `inspect.getsource`, `ast.parse`, `dedent`, `ast.unparse`, `', '.join`, `value_to_source`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:139 (CallableExpression.__init__)`

### `update_case_in_case_query`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L349-L406`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L349-L406) (58 LOC)

```python
def update_case_in_case_query(case_query: CaseQuery, conclusions: dict[str, Any])
```

**Explanation:** Writes derived `conclusions` onto `case_query.case` while respecting the target container/scalar type semantics of `SQLTable` and dataclass cases. Merges into existing `set` or deduplicated `list` attributes, initializes `None` list/set fields based on `attribute_type`, unwraps single-element iterables for scalar attributes, raises `ValueError` on type mismatches, and delegates plain `Case`/dict objects directly to `case_query.case.update(conclusions)`.

**Contract (Docstring):** Update the case with the conclusions.

**Parameters:**
- `case_query`: `CaseQuery` — The case query that contains the case to update.
- `conclusions`: `dict[str, Any]` — The conclusions to update the case with.

**Implementation Details:**
- Key calls: `isinstance`, `is_dataclass`, `conclusions.items`, `getattr`, `get_case_attribute_type`, `attribute.update`, `make_set`, `attribute.append`, `any`, `attribute.extend` (+8 more)
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:81 (general_rdr_classify)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:186 (update_case_with_conclusion_output)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:215 (get_an_updated_case_copy)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1543 (MultiClassRDR._classify)`

### `is_value_conflicting`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L409-L417`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L409-L417) (9 LOC)

```python
def is_value_conflicting(conclusion: Any, target: Any) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `conclusion`: `Any` — The conclusion to check.
- `target`: `Any` — The target to compare the conclusion with.

**Returns:** `bool` — Whether the conclusion is conflicting with the target by have different values for same type categories.

**Implementation Details:**
- Key calls: `have_common_types`, `make_set(conclusion).issubset`, `make_set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1704 (MultiClassRDR.stop_wrong_conclusion_else_add_it)`

### `have_common_types`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L420-L429`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L420-L429) (10 LOC)

```python
def have_common_types(conclusion: Any, target: Any) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `conclusion`: `Any` — The conclusion to check.
- `target`: `Any` — The target to compare the conclusion with.

**Returns:** `bool` — Whether the conclusion shares some types with the target.

**Implementation Details:**
- Key calls: `len`, `conclusion_types.intersection`, `type`, `make_set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:415 (is_value_conflicting)`

### `calculate_precision_and_recall`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L432-L455`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L432-L455) (24 LOC)

```python
def calculate_precision_and_recall(pred_cat: dict[str, Any], target: dict[str, Any]) -> tuple[list[bool], list[bool]]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `pred_cat`: `dict[str, Any]` — The predicted category.
- `target`: `dict[str, Any]` — The target category.

**Returns:** `tuple[list[bool], list[bool]]` — The precision and recall of the classifier.

**Implementation Details:**
- Key calls: `target.items`, `recall.append`, `recall.extend`, `make_set`, `pred_cat.items`, `precision.extend`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:109 (is_matching)`

### `ask_llm`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L458-L471`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L458-L471) (14 LOC)

```python
def ask_llm(prompt)
```

**Explanation:** Sends a synchronous prompt to a local Ollama server (`http://localhost:11434/api/generate`, model `'codellama:7b-instruct'`) via `requests.post` and returns the stripped response string (or a formatted error string if the HTTP call fails). Currently unreferenced in production code.

**Parameters:**
- `prompt`

**Implementation Details:**
- Key calls: `requests.post`, `response.json`, `result.get('response', '').strip`, `result.get`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `get_case_attribute_type`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L474-L504`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L474-L504) (31 LOC)

```python
def get_case_attribute_type(original_case: Any, attribute_name: str, known_value: Any | None=None) -> type
```

**Explanation:** Infers the concrete Python `type` of `attribute_name` on `original_case`. Returns `type(known_value)` if already known; otherwise inspects type hints via `get_hint_for_attribute`, unwraps `Optional[T]` (`Union[T, None]`, raising `ValueError` for unions of >2 types), and converts typing origins/hints via `typing_to_python_type`.

**Parameters:**
- `original_case`: `Any` — The case to get the attribute from.
- `attribute_name`: `str` — The name of the attribute.
- `known_value`: `Any | None` = `None` — A known value of the attribute.

**Returns:** `type` — The type of the attribute.

**Implementation Details:**
- Key calls: `type`, `hasattr`, `get_hint_for_attribute`, `typing_to_python_type`, `len`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:371 (update_case_in_case_query)`

### `contains_return_statement`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L507-L519`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L507-L519) (13 LOC)

```python
def contains_return_statement(source: str) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `source`: `str` — The source code to check.

**Returns:** `bool` — True if the source code contains a return statement, False otherwise.

**Implementation Details:**
- Key calls: `ast.parse`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:129 (CustomInteractiveShell.run_cell)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_user_interface/test_ipython.py:21 (IpythonShell.run_cell)`

### `get_names_used`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L522-L523`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L522-L523) (2 LOC)

```python
def get_names_used(node)
```

**Explanation:** Walks an AST `node` with `ast.walk` and returns the set of all `ast.Name.id` identifier strings referenced within it. Used by `extract_dependencies` to trace variable dependencies backward from a `return` statement.

**Parameters:**
- `node`

**Implementation Details:**
- Key calls: `ast.walk`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:535 (extract_dependencies)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:567 (extract_dependencies.handle_stmt)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:565 (extract_dependencies.handle_stmt)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:548 (extract_dependencies.handle_stmt)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:544 (extract_dependencies.handle_stmt)`

### `extract_dependencies`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L526-L582`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L526-L582) (57 LOC)

```python
def extract_dependencies(code_lines)
```

**Explanation:** Performs backward program slicing over `code_lines` captured in the interactive IPython shell so only statements contributing to the final `return` expression are kept in the generated rule. Validates that the final AST statement is a valued `ast.Return`, initializes `needed = get_names_used(final_stmt.value)`, walks preceding statements in reverse using the nested `handle_stmt` helper to preserve required assignments, functions, and control-flow blocks, and appends the final `return` line.

**Parameters:**
- `code_lines`

**Implementation Details:**
- Key calls: `required_lines.append`, `reversed`, `handle_stmt`, `isinstance`, `id`, `required_lines.extend`, `required_lines.insert`, `enumerate`, `get_names_used`, `ValueError` (+2 more)
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:210 (IPythonShell.update_user_input_from_code_lines)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_user_interface/test_ipython.py:53 (IpythonShellManager.run)`

#### `extract_dependencies.<locals>.handle_stmt`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L539-L569`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L539-L569) (31 LOC)

```python
def handle_stmt(stmt, needed)
```

**Explanation:** Recursive statement-slicing predicate inside `extract_dependencies` that decides whether `stmt` affects any identifier in `needed` and expands `needed` with its right-hand-side/condition inputs. Handles `ast.Assign`, `ast.AugAssign`, `ast.FunctionDef` (pulling in all names inside the function body), and compound `For`/`While`/`If` blocks by recursing over their bodies, `orelse` branches, loop iterators, and test conditions.

**Parameters:**
- `stmt`
- `needed`

**Implementation Details:**
- Recursive implementation.
- Key calls: `isinstance`, `any`, `needed.update`, `get_names_used`, `ast.walk`, `needed.add`, `getattr`, `handle_stmt`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `extract_dependencies` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `typing_to_python_type`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L585-L603`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L585-L603) (19 LOC)

```python
def typing_to_python_type(typing_hint: type) -> type
```

**Explanation:** Convert a typing hint to a python type.

**Parameters:**
- `typing_hint`: `type` — The typing hint to convert.

**Returns:** `type` — The python type.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:239 (CaseQuery.attribute_type)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:504 (get_case_attribute_type)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:496 (get_case_attribute_type)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:494 (get_case_attribute_type)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:492 (get_case_attribute_type)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:488 (get_case_attribute_type)` (+2 more)

### `capture_variable_assignment`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L606-L625`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L606-L625) (20 LOC)

```python
def capture_variable_assignment(code: str, variable_name: str) -> str | None
```

**Explanation:** Capture the assignment of a variable in the given code.

**Parameters:**
- `code`: `str` — The code to analyze.
- `variable_name`: `str` — The name of the variable to capture.

**Returns:** `str | None` — The assignment statement or None if not found.

**Implementation Details:**
- Key calls: `ast.walk`, `isinstance`, `ast.get_source_segment`, `ast.parse`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `get_func_rdr_model_path`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L628-L641`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L628-L641) (14 LOC)

```python
def get_func_rdr_model_path(func: Callable, model_dir: str, include_file_name: bool=False) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `func`: `Callable` — The function to get the model path for.
- `model_dir`: `str` — The directory to save the model to.
- `include_file_name`: `bool` = `False` — Whether to include the file name in the model name.

**Returns:** `str` — The path to the model file.

**Implementation Details:**
- Key calls: `os.path.join`, `get_func_rdr_model_name`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `get_func_rdr_model_name`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L644-L659`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L644-L659) (16 LOC)

```python
def get_func_rdr_model_name(func: Callable, include_file_name: bool=False) -> str
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `func`: `Callable` — The function to get the model name for.
- `include_file_name`: `bool` = `False` — Whether to include the file name in the model name.

**Returns:** `str` — The name of the model.

**Implementation Details:**
- Key calls: `str_to_snake_case`, `get_method_file_name(func).split(os.sep)[-1].split`, `get_method_file_name(func).split`, `get_method_file_name`, `get_method_class_name_if_exists`, `get_method_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:125 (load_or_create_func_rdr_model)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:234 (create_case_from_method)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:246 (MockRDRDecorator.decorator.wrapper)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:247 (MockRDRDecorator.decorator.wrapper)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:253 (RDRDecorator.initialize_rdr_model_name_and_load)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:640 (get_func_rdr_model_path)` (+1 more)

### `get_file_that_ends_with`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L662-L673`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L662-L673) (12 LOC)

```python
def get_file_that_ends_with(directory_path: str, suffix: str) -> str | None
```

**Explanation:** Get the file that ends with the given suffix in the model directory.

**Parameters:**
- `directory_path`: `str` — The path to the directory where the file is located.
- `suffix`: `str` — The suffix to search for.

**Returns:** `str | None` — The path to the file that ends with the given suffix, or None if not found.

**Implementation Details:**
- Key calls: `os.listdir`, `f.endswith`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:649 (RippleDownRules.get_model_name_from_model_path)`

### `get_function_return_type`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L676-L687`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L676-L687) (12 LOC)

```python
def get_function_return_type(func: Callable) -> type | None | tuple[type, ...]
```

**Explanation:** Get the return type of a function.

**Parameters:**
- `func`: `Callable` — The function to get the return type for.

**Returns:** `type | None | tuple[type, ...]` — The return type of the function, or None if not specified.

**Implementation Details:**
- Key calls: `get_type_from_type_hint`, `inspect.signature`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1100 (RDRWithCodeWriter.update_from_python)`

### `get_type_from_type_hint`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L690-L701`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L690-L701) (12 LOC)

```python
def get_type_from_type_hint(type_hint: type) -> type | tuple[type, ...]
```

**Explanation:** Extracts the inner type or tuple of types from a return `type_hint` annotation whose origin is `None`, `list`, `set`, `Union`, or `Iterator`, raising `TypeError` for unsupported container origins. Normalizes bare hints via `typing_to_python_type` and returns `args` when parameterized.

**Parameters:**
- `type_hint`: `type`

**Returns:** `type | tuple[type, ...]`

**Implementation Details:**
- Key calls: `len`, `typing_to_python_type`, `TypeError`, `get_args`, `get_origin`
- Raises: `TypeError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1098 (RDRWithCodeWriter.update_from_python)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:233 (get_origin_type_of_function_output)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:687 (get_function_return_type)`

### `get_class_file_path`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L704-L708`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L704-L708) (5 LOC)

```python
def get_class_file_path(cls)
```

**Explanation:** Get the file path of a class.

**Returns:** Returns `os.path.abspath(inspect.getfile(cls))`.

**Implementation Details:**
- Key calls: `os.path.abspath`, `inspect.getfile`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:326 (AI.get_output_type_class_source.get_class_source)`

### `get_function_representation`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L711-L723`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L711-L723) (13 LOC)

```python
def get_function_representation(func: Callable) -> str
```

**Explanation:** Get a string representation of a function, including its module and class if
applicable.

**Parameters:**
- `func`: `Callable` — The function to represent.

**Returns:** `str` — A string representation of the function.

**Implementation Details:**
- Key calls: `get_method_class_name_if_exists`, `get_method_name`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `get_method_args_as_dict`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L726-L745`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L726-L745) (20 LOC)

```python
def get_method_args_as_dict(method: Callable, *args, **kwargs) -> dict[str, Any]
```

**Explanation:** Get the arguments of a method as a dictionary.

**Parameters:**
- `method`: `Callable` — The method to get the arguments from.
- `*args` — The positional arguments.
- `**kwargs` — The keyword arguments.

**Returns:** `dict[str, Any]` — A dictionary of the arguments.

**Implementation Details:**
- Key calls: `dict`, `zip`, `tuple`, `kwargs.values`, `list`, `map`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:232 (create_case_from_method)`

### `get_method_class_if_exists`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L748-L763`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L748-L763) (16 LOC)

```python
def get_method_class_if_exists(method: Callable, *args) -> type | None
```

**Explanation:** Get the class of a method if it has one.

**Parameters:**
- `method`: `Callable` — The method to get the class of.
- `*args`

**Returns:** `type | None` — The class of the method, if it exists otherwise None.

**Implementation Details:**
- Key calls: `hasattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:241 (get_arg_type_of_function_output)`

### `flatten_list`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L766-L773`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L766-L773) (8 LOC)

```python
def flatten_list(a: list)
```

**Explanation:** Flattens one level of nested iterables in list `a` by extending with `list(c)` whenever `is_iterable(c)` holds and appending non-iterables directly. Currently exercised in tests (`TEST_ONLY`).

**Parameters:**
- `a`: `list`

**Implementation Details:**
- Key calls: `is_iterable`, `a_flattened.extend`, `list`, `a_flattened.append`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (1 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Test references: `test/krrood_test/test_ripple_down_rules/test_relational_rdr.py:106 (RelationalRDRTestCase.test_parse_relational_conclusions)`

### `make_list`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L776-L782`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L776-L782) (7 LOC)

```python
def make_list(value: Any) -> list
```

**Explanation:** Make a list from a value.

**Parameters:**
- `value`: `Any` — The value to make a list from.

**Returns:** `list` — Returns `list(value) if is_iterable(value) else [value]`.

**Implementation Details:**
- Key calls: `is_iterable`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (19 sites) (cross-pkg: 0, intra-pkg: 19, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:198 (CallableExpression.__call__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:85 (Case.__setitem__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:84 (Case.__setitem__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:82 (Case.__setitem__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:179 (CaseAttribute.from_obj)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:201 (CaseAttribute.__eq__)` (+13 more)

### `is_iterable`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L785-L793`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L785-L793) (9 LOC)

```python
def is_iterable(obj: Any) -> bool
```

**Explanation:** Check if an object is iterable.

**Parameters:**
- `obj`: `Any` — The object to check.

**Returns:** `bool` — Returns `callable(getattr(obj, '__iter__', None)) and (not isinstance(obj, (str, type, bytes, bytearray)))`.

**Implementation Details:**
- Key calls: `callable`, `getattr`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (9 sites) (cross-pkg: 0, intra-pkg: 9, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:151 (CallableExpression.__init__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:555 (RippleDownRules.should_i_ask_the_expert_for_a_target)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:395 (update_case_in_case_query)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:390 (update_case_in_case_query)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:769 (flatten_list)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:782 (make_list)` (+3 more)

### `get_type_from_string`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L796-L819`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L796-L819) (24 LOC)

```python
def get_type_from_string(type_path: str)
```

**Explanation:** Get a type from a string describing its path using the format
"module_path.ClassName".

**Parameters:**
- `type_path`: `str` — The path to the type.

**Implementation Details:**
- Key calls: `getattr`, `type`, `importlib.import_module`, `module_path.split`, `'.'.join`, `abs`, `len`, `type_path.rsplit`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `get_full_class_name`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L822-L830`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L822-L830) (9 LOC)

```python
def get_full_class_name(cls)
```

**Explanation:** Returns the full name of a class, including the module name.
Copied from: https://github.com/tomsch420/random-events/blob/master/src/random_events/utils.py#L6C1-L21C101

**Returns:** The full name of the class

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `recursive_subclasses`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L833-L842`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L833-L842) (10 LOC)

```python
def recursive_subclasses(cls)
```

**Explanation:** Copied from: https://github.com/tomsch420/random-events/blob/master/src/random_events/utils.py#L6C1-L21C101

**Returns:** A list of the classes subclasses.

**Implementation Details:**
- Recursive implementation.
- Key calls: `cls.__subclasses__`, `recursive_subclasses`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `_pickle_thread`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L845-L859`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L845-L859) (15 LOC)

```python
def _pickle_thread(thread_obj) -> Any
```

**Explanation:** Return a plain object with user-defined attributes but no thread behavior.

**Parameters:**
- `thread_obj`

**Returns:** `Any` — Returns `dummy`.

**Implementation Details:**
- Key calls: `thread_obj.__dict__.items`, `print`, `attr.startswith`, `setattr`, `DummyThread`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:862 (<module>)`

### `copy_case`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L865-L889`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L865-L889) (25 LOC)

```python
def copy_case(case: Case | SQLTable) -> Case | SQLTable | Any
```

**Explanation:** Creates a safe working copy of `case` so speculative RDR classification and forward-chaining updates do not mutate the caller's original object. Delegates SQLAlchemy `SQLTable` rows to `copy_orm_instance_with_relationships`, returns a shallow copy for `dict`/`UserDict`, and performs a 1-level shallow copy of object and iterable public attributes for dataclasses and regular objects (ignoring read-only properties).

**Contract (Docstring):** Copy a case.

**Parameters:**
- `case`: `Case | SQLTable` — The case to copy.

**Returns:** `Case | SQLTable | Any` — The copied case.

**Implementation Details:**
- Key calls: `isinstance`, `copy_orm_instance_with_relationships`, `copy`, `dir`, `attr.startswith`, `callable`, `getattr`, `is_iterable`, `setattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (7 sites) (cross-pkg: 0, intra-pkg: 7, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:437 (show_current_and_corner_cases)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:435 (show_current_and_corner_cases)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:338 (CaseQuery.__copy__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:51 (general_rdr_classify)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:205 (get_an_updated_case_copy)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1255 (RDRWithCodeWriter._get_types_to_import)` (+1 more)

### `copy_orm_instance`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L892-L917`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L892-L917) (26 LOC)

```python
def copy_orm_instance(instance: SQLTable) -> SQLTable
```

**Explanation:** Safely deep-copies a SQLAlchemy `SQLTable` ORM instance without corrupting session state. Inspects `sql_inspect(instance).session`, temporarily expunges `instance` from its active `Session`, runs `deepcopy(instance)`, and re-adds the original `instance` to the session (falling back to plain `deepcopy` or returning `instance` when detached or uncopyable).

**Contract (Docstring):** Copy an ORM instance by expunging it from the session then deep copying it and
adding it back to the session.

This is useful when you want to copy an instance and make changes to it without
affecting the original instance.

**Parameters:**
- `instance`: `SQLTable` — The instance to copy.

**Returns:** `SQLTable` — The copied instance.

**Implementation Details:**
- Key calls: `session.expunge`, `deepcopy`, `session.add`, `logger.debug`, `sql_inspect`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:927 (copy_orm_instance_with_relationships)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:930 (copy_orm_instance_with_relationships)`

### `copy_orm_instance_with_relationships`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L920-L936`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L920-L936) (17 LOC)

```python
def copy_orm_instance_with_relationships(instance: SQLTable) -> SQLTable
```

**Explanation:** Copy an ORM instance with its relationships (i.e. its foreign keys).

**Parameters:**
- `instance`: `SQLTable` — The instance to copy.

**Returns:** `SQLTable` — The copied instance.

**Implementation Details:**
- Key calls: `class_mapper`, `getattr`, `copy_orm_instance`, `setattr`, `logger.debug`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:873 (copy_case)`

### `get_value_type_from_type_hint`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L939-L971`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L939-L971) (33 LOC)

```python
def get_value_type_from_type_hint(attr_name: str, obj: Any) -> type
```

**Explanation:** Resolves the element or scalar value type of `attr_name` on a function or object `obj`. Inspects `get_type_hints(obj)` for functions or `get_hint_for_attribute` for objects, falls back to the runtime attribute value's type if unannotated, extracts `args[0]` for container origins (`list`, `set`, `tuple`, `type`, `dict`), and raises `ValueError` when no usable type can be determined.

**Contract (Docstring):** Get the value type from the type hint of an object attribute.

**Parameters:**
- `attr_name`: `str` — The name of the attribute.
- `obj`: `Any` — The object to get the attributes from.

**Returns:** `type`

**Implementation Details:**
- Key calls: `ValueError`, `hasattr`, `getattr`, `type`, `get_type_hints`, `get_origin`, `get_args`, `get_hint_for_attribute`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:372 (create_case_attribute_from_iterable_attribute)`

### `get_hint_for_attribute`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L974-L997`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L974-L997) (24 LOC)

```python
def get_hint_for_attribute(attr_name: str, obj: Any) -> tuple[type | None, type | None, tuple[type]]
```

**Explanation:** Get the type hint for an attribute of an object.

**Parameters:**
- `attr_name`: `str` — The name of the attribute.
- `obj`: `Any` — The object to get the attribute from.

**Returns:** `tuple[type | None, type | None, tuple[type]]` — The type hint of the attribute.

**Implementation Details:**
- Key calls: `get_origin_and_args_from_type_hint`, `isinstance`, `ValueError`, `get_type_hints`, `type`, `getattr`, `hasattr`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:486 (get_case_attribute_type)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:956 (get_value_type_from_type_hint)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1146 (get_attribute_by_type)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1140 (get_attribute_by_type)`

### `get_origin_and_args_from_type_hint`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1000-L1014`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1000-L1014) (15 LOC)

```python
def get_origin_and_args_from_type_hint(type_hint: type) -> tuple[type | None, tuple[type]]
```

**Explanation:** Get the origin and arguments from a type hint.W.

**Parameters:**
- `type_hint`: `type` — The type hint to get the origin and arguments from.

**Returns:** `tuple[type | None, tuple[type]]` — The origin and arguments of the type hint.

**Implementation Details:**
- Key calls: `get_origin`, `get_args`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:229 (CaseQuery.attribute_type)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:996 (get_hint_for_attribute)`

### `table_rows_as_str`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1017-L1062`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1017-L1062) (46 LOC)

```python
def table_rows_as_str(row_dicts: list[dict[str, Any]], columns_per_row: int=20)
```

**Explanation:** Formats a list of case attribute dictionaries (`row_dicts`) into a terminal-width-aware `tabulate(..., tablefmt='simple_grid')` ASCII table for `show_current_and_corner_cases`. Chunks columns by `columns_per_row`, transposes key-value pairs across rows (side-by-side for current vs. corner case), truncates values at 100 chars, lowercases `'True'`/`'False'`, and caps column widths using `shutil.get_terminal_size`.

**Contract (Docstring):** Print a table row.

**Parameters:**
- `row_dicts`: `list[dict[str, Any]]` — The rows to print.
- `columns_per_row`: `int` = `20` — The maximum number of columns per row.

**Implementation Details:**
- Key calls: `'\n'.join`, `all_table_rows.append`, `tabulate`, `len`, `shutil.get_terminal_size`, `list`, `map`, `v.lower`, `str`, `zip` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:449 (show_current_and_corner_cases)`

### `row_to_dict`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1065-L1070`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1065-L1070) (6 LOC)

```python
def row_to_dict(obj)
```

**Explanation:** Converts a SQLAlchemy ORM model row `obj` into a plain `{col.name: value}` dictionary over `obj.__table__.columns`, excluding primary-key and foreign-key columns so only domain feature attributes appear in prompts and `Oracle` comparisons.

**Parameters:**
- `obj`

**Implementation Details:**
- Key calls: `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:429 (show_current_and_corner_cases)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:427 (show_current_and_corner_cases)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:632 (Oracle._attribute_dict)`

### `dataclass_to_dict`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1073-L1087`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1073-L1087) (15 LOC)

```python
def dataclass_to_dict(obj)
```

**Explanation:** Convert a dataclass to a dictionary.

**Parameters:**
- `obj` — The dataclass to convert.

**Returns:** The dictionary representation of the dataclass.

**Implementation Details:**
- Key calls: `is_dataclass`, `getattr`, `fields`, `f.name.startswith`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:433 (show_current_and_corner_cases)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:431 (show_current_and_corner_cases)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:634 (Oracle._attribute_dict)`

### `get_attribute_name`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1090-L1115`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1090-L1115) (26 LOC)

```python
def get_attribute_name(obj: Any, attribute: Any | None=None, attribute_type: type | None=None, possible_value: Any | None=None) -> str | None
```

**Explanation:** Resolves an attribute's name on `obj` from any combination of its value (`get_attribute_name_from_value`), its declared `attribute_type`, or a `possible_value` (`get_attribute_by_type`). Currently unreferenced in production code.

**Contract (Docstring):** Get the name of an attribute from an object.

The attribute can be given as a value, a type or a target value. And this method
will try to find the attribute name using the given information.

**Parameters:**
- `obj`: `Any` — The object to get the attribute name from.
- `attribute`: `Any | None` = `None` — The attribute to get the name of.
- `attribute_type`: `type | None` = `None` — The type of the attribute to get the name of.
- `possible_value`: `Any | None` = `None` — A possible value of the attribute to get the name of.

**Returns:** `str | None` — The name of the attribute.

**Implementation Details:**
- Key calls: `get_attribute_by_type`, `type`, `get_attribute_name_from_value`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `get_attribute_by_type`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1118-L1152`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1118-L1152) (35 LOC)

```python
def get_attribute_by_type(obj: Any, prop_type: type) -> tuple[str | None, Any | None]
```

**Explanation:** Searches public non-callable attributes of `obj` (skipping SQLAlchemy `MetaData`/`registry`) to find the first attribute matching `prop_type` either by `isinstance` on the runtime value, by matching an element of a non-string iterable value, or by checking type hints and container argument hints via `get_hint_for_attribute`. Returns `(name, prop_value)` or `(None, None)`.

**Contract (Docstring):** Get a property from an object by type.

**Parameters:**
- `obj`: `Any` — The object to get the property from.
- `prop_type`: `type` — The type of the property.

**Returns:** `tuple[str | None, Any | None]`

**Implementation Details:**
- Key calls: `dir`, `name.startswith`, `callable`, `getattr`, `isinstance`, `hasattr`, `len`, `any`, `get_hint_for_attribute`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1112 (get_attribute_name)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1114 (get_attribute_name)`

### `get_attribute_name_from_value`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1155-L1167`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1155-L1167) (13 LOC)

```python
def get_attribute_name_from_value(obj: Any, attribute_value: Any) -> str | None
```

**Explanation:** Get the name of an attribute from an object.

**Parameters:**
- `obj`: `Any` — The object to get the attribute name from.
- `attribute_value`: `Any` — The attribute value to get the name of.

**Returns:** `str | None` — Returns `name`.

**Implementation Details:**
- Key calls: `dir`, `name.startswith`, `callable`, `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1110 (get_attribute_name)`

### `get_attribute_values_transitively`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1170-L1195`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1170-L1195) (26 LOC)

```python
def get_attribute_values_transitively(obj: Any, attribute: Any) -> Any
```

**Explanation:** Recursively traverses iterables and dicts to collect `getattr(..., attribute)` across nested elements, flattening nested sets via `set().union(*all_values)` when `can_be_a_set(all_values)` holds or returning `set(all_values)` otherwise. Currently unreferenced.

**Contract (Docstring):** Get an attribute from a python object, if it is iterable, get the attribute values
from all elements and unpack them into a list.

**Parameters:**
- `obj`: `Any` — The object to get the sub attribute from.
- `attribute`: `Any` — The  attribute to get.

**Returns:** `Any`

**Implementation Details:**
- Recursive implementation.
- Key calls: `getattr`, `hasattr`, `isinstance`, `get_attribute_values_transitively`, `obj.values`, `can_be_a_set`, `set().union`, `set`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `can_be_a_set`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1198-L1212`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1198-L1212) (15 LOC)

```python
def can_be_a_set(value: Any) -> bool
```

**Explanation:** Check if a value can be a set.

**Parameters:**
- `value`: `Any` — The value to check.

**Returns:** `bool`

**Implementation Details:**
- Key calls: `hasattr`, `isinstance`, `len`, `any`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1191 (get_attribute_values_transitively)`

### `get_all_subclasses`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1215-L1226`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1215-L1226) (12 LOC)

```python
def get_all_subclasses(cls: type) -> dict[str, type]
```

**Explanation:** Get all subclasses of a class recursively.

**Returns:** `dict[str, type]` — A dictionary of all subclasses.

**Implementation Details:**
- Recursive implementation.
- Key calls: `cls.__subclasses__`, `sub_cls.__name__.lower`, `all_subclasses.update`, `get_all_subclasses`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `make_tuple`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1229-L1233`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1229-L1233) (5 LOC)

```python
def make_tuple(value: Any) -> Any
```

**Explanation:** Make a tuple from a value.

**Parameters:**
- `value`: `Any`

**Returns:** `Any` — Returns `tuple(value) if is_iterable(value) else (value,)`.

**Implementation Details:**
- Key calls: `is_iterable`, `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/field_info.py:103 (FieldInfo.__init__)`

### `make_set`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1236-L1242`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1236-L1242) (7 LOC)

```python
def make_set(value: Any) -> set
```

**Explanation:** Normalizes any scalar or iterable `value` into a Python `set` (`set(value)` when `is_iterable(value)` is `True`, else `{value}`). This is the single most heavily called cross-package RDR utility, invoked 20+ times inside `semantic_digital_twin`'s generated `world_semantic_annotations_mcrdr.py` classifier as well as across `krrood-rdr`.

**Contract (Docstring):** Make a set from a value.

**Parameters:**
- `value`: `Any` — The value to make a set from.

**Returns:** `set`

**Implementation Details:**
- Key calls: `is_iterable`, `set`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (20 sites) (cross-pkg: 20, intra-pkg: 28, dynamic: 0, tests: 20)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr.py:61 (classify)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr.py:66 (classify)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr.py:71 (classify)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr.py:76 (classify)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr.py:81 (classify)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr.py:86 (classify)` (+14 more)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:226 (CaseQuery.attribute_type)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:237 (CaseQuery.attribute_type)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:233 (CaseQuery.attribute_type)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:66 (general_rdr_classify)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:152 (update_case_and_conclusions_with_rule_output)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:175 (update_case_with_conclusion_output)` (+22 more)
- Test references: `test/krrood_test/test_ripple_down_rules/test_helpers/helpers.py:140 (get_fit_mcrdr)`, `test/krrood_test/test_ripple_down_rules/test_helpers/helpers.py:202 (get_fit_grdr)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:180 (TestRDR.test_load_mcrdr_from_python)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:195 (TestRDR.test_load_grdr_from_python)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:316 (TestRDR.test_fit_mcrdr_with_no_targets)` (+15 more)

### `make_value_or_raise_error`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1245-L1256`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1245-L1256) (12 LOC)

```python
def make_value_or_raise_error(value: Any) -> Any
```

**Explanation:** Make a value or raise an error if the value is not a single value.

**Parameters:**
- `value`: `Any` — The value to check.

**Returns:** `Any`

**Implementation Details:**
- Key calls: `hasattr`, `isinstance`, `len`, `list`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `tree_to_graph`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1259-L1281`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1259-L1281) (23 LOC)

```python
def tree_to_graph(root_node: Node) -> nx.DiGraph
```

**Explanation:** Convert anytree to a networkx graph.

**Parameters:**
- `root_node`: `Node` — The root node of the tree.

**Returns:** `nx.DiGraph` — A networkx graph.

**Implementation Details:**
- Key calls: `add_edges`, `get_unique_node_names_func`, `nx.DiGraph`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1740 (draw_tree)`

#### `tree_to_graph.<locals>.add_edges`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1269-L1278`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1269-L1278) (10 LOC)

```python
def add_edges(node)
```

**Explanation:** Recursive DFS helper inside `tree_to_graph` that adds uniquely named nodes (via `unique_node_names`) and directed weighted edges (`weight=child.weight`) from an `anytree.Node` tree into a `networkx.DiGraph`.

**Parameters:**
- `node`

**Implementation Details:**
- Recursive implementation.
- Key calls: `unique_node_names`, `graph.add_node`, `graph.add_edge`, `add_edges`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `tree_to_graph` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `get_unique_node_names_func`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1284-L1302`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1284-L1302) (19 LOC)

```python
def get_unique_node_names_func(root_node) -> Callable[[Node], str]
```

**Explanation:** Collects every node in the tree rooted at `root_node` via `get_all_nodes` and returns a `nodenamefunc(node)` closure that disambiguates duplicate `node.name` strings by appending `_{node_idx}` for subsequent occurrences. Shared by `FilteredDotExporter`, `render_tree`, and `tree_to_graph`.

**Parameters:**
- `root_node`

**Returns:** `Callable[[Node], str]`

**Implementation Details:**
- Key calls: `get_all_nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1267 (tree_to_graph)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1481 (FilteredDotExporter.__init__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1703 (render_tree)`

#### `get_unique_node_names_func.<locals>.get_all_nodes`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1287-L1290`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1287-L1290) (4 LOC)

```python
def get_all_nodes(node)
```

**Explanation:** Recursive pre-order traversal helper inside `get_unique_node_names_func` that appends every descendant of `node` into the outer `nodes` list so duplicate node names can be indexed deterministically.

**Parameters:**
- `node`

**Implementation Details:**
- Recursive implementation.
- Key calls: `nodes.append`, `get_all_nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `get_unique_node_names_func` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `get_unique_node_names_func.<locals>.nodenamefunc`

- **Kind:** `nested_function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1294-L1300`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1294-L1300) (7 LOC)

```python
def nodenamefunc(node: Node)
```

**Explanation:** Set the node name for the dot exporter.

**Parameters:**
- `node`: `Node`

**Returns:** Returns `node.name if node_idx == 0 else f'{node.name}_{node_idx}'`.

**Implementation Details:**
- Key calls: `similar_nodes.index`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Local helper inside active function `get_unique_node_names_func` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `edge_attr_setter`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1305-L1311`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1305-L1311) (7 LOC)

```python
def edge_attr_setter(parent, child)
```

**Explanation:** Set the edge attributes for the dot exporter.

**Parameters:**
- `parent`
- `child`

**Implementation Details:**
- Key calls: `hasattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1709 (render_tree)`

### `render_tree`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1670-L1724`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1670-L1724) (55 LOC)

```python
def render_tree(root: Node, use_dot_exporter: bool=False, filename: str='scrdr', only_nodes: list[Node]=None, show_in_console: bool=False, color_map: Callable[[Node], str] | None=None, view: bool=False, use_legend: bool=True) -> None
```

**Explanation:** Renders an RDR `anytree.Node` hierarchy to the console (`RenderTree`) and/or exports it via `FilteredDotExporter` with rule-status fill colors (`color_map` or `node.color`), edge labels (`edge_attr_setter`), and an optional legend. Either opens an interactive Graphviz viewer (`view=True`) or writes `{filename}.dot` and attempts `{filename}.svg` (logging a warning if the `dot` executable is unavailable).

**Contract (Docstring):** Render the tree using the console and optionally export it to a dot file.

**Parameters:**
- `root`: `Node` — The root node of the tree.
- `use_dot_exporter`: `bool` = `False` — Whether to export the tree to a dot file.
- `filename`: `str` = `'scrdr'` — The name of the file to export the tree to.
- `only_nodes`: `list[Node]` = `None` — A list of nodes to include in the dot export.
- `show_in_console`: `bool` = `False` — Whether to print the tree to the console.
- `color_map`: `Callable[[Node], str] | None` = `None` — A function that returns a color for certain nodes.
- `view`: `bool` = `False` — Whether to view the dot file in a viewer.
- `use_legend`: `bool` = `True` — Whether to show the legend or not.

**Returns:** `None`

**Implementation Details:**
- Key calls: `get_unique_node_names_func`, `FilteredDotExporter`, `color_map`, `getattr`, `de.to_source().view`, `de.to_source`, `de.to_dotfile`, `de.to_picture`, `logger.warning`, `RenderTree` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 4)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:110 (CaseQuery.render_rule_tree)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:202 (RippleDownRules.render_evaluated_rule_tree)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:198 (RippleDownRules.render_evaluated_rule_tree)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_rdr.py:123 (TestRDR.test_read_scrdr_tree)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:168 (TestRDR.test_read_mcrdr_tree)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:272 (TestRDR.test_fit_scrdr_with_no_targets)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:358 (TestRDR.test_fit_grdr_with_no_targets)`

### `draw_tree`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1727-L1771`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1727-L1771) (45 LOC)

```python
def draw_tree(root: Node | None, fig: Figure) -> None
```

**Explanation:** Draws an RDR tree onto a Matplotlib `Figure` during animated fitting (`RippleDownRules.fit(animate_tree=True)`). Converts `root` to a NetworkX graph via `tree_to_graph`, computes hierarchical positions with `nx.drawing.nx_agraph.graphviz_layout(..., prog='dot')` scaled to a `13x10` figure, draws nodes and edge weights, and calls `plt.pause(0.1)`.

**Contract (Docstring):** Draw the rule tree on the figure, replacing what the figure showed before.

**Parameters:**
- `root`: `Node | None` — The root rule of the tree; nothing is drawn if it is `None`.
- `fig`: `Figure` — The figure to draw on.

**Returns:** `None`

**Implementation Details:**
- Key calls: `plt.pause`, `nx.draw_networkx_edge_labels`, `nx.get_edge_attributes`, `fig.gca`, `nx.draw`, `pos.items`, `max`, `pos.values`, `nx.drawing.nx_agraph.graphviz_layout`, `fig.set_size_inches` (+2 more)
- Raises: `ModuleNotFoundError` (If matplotlib is not installed.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:612 (RippleDownRules.update_figures)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:608 (RippleDownRules.update_figures)`
- Test references: `test/krrood_test/test_optional_modules.py:125 (test_drawing_a_rule_tree_without_matplotlib_raises)`

### `encapsulate_code_lines_into_a_function`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1774-L1799`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1774-L1799) (26 LOC)

```python
def encapsulate_code_lines_into_a_function(code_lines: list[str], function_name: str, function_signature: str, func_doc: str, case_query: CaseQuery) -> str
```

**Explanation:** Turns sliced IPython shell lines (`code_lines`) into a complete named helper function plus a trailing `return <function_name>(case)` (or `return <function_name>(**case)` for `case_query.is_function`) call by delegating body wrapping to `encapsulate_user_input`. Called by `IPythonShell.update_user_input_from_code_lines`.

**Contract (Docstring):** Encapsulate the given code lines into a function with the specified name, signature,
and docstring.

**Parameters:**
- `code_lines`: `list[str]` — The lines of code to include in the user input.
- `function_name`: `str` — The name of the function to include in the user input.
- `function_signature`: `str` — The function signature to include in the user input.
- `func_doc`: `str` — The function docstring to include in the user input.
- `case_query`: `CaseQuery` — The case query object.

**Returns:** `str`

**Implementation Details:**
- Key calls: `code.strip`, `encapsulate_user_input`, `'\n'.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:214 (IPythonShell.update_user_input_from_code_lines)`

## Classes

### Class `IDGenerator`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L87-L106`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L87-L106) | **Class references:** 0 prod, 0 test

A class that generates incrementing, unique IDs and caches them for every object
this is called on.

#### `IDGenerator.__call__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L98-L106`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L98-L106) (9 LOC)

```python
def __call__(self, obj: Any) -> int
```

**Explanation:** Creates a unique ID and caches it for every object this is called on.

**Parameters:**
- `obj`: `Any` — The object to generate a unique ID for, must be hashable.

**Returns:** `int` — The unique ID.

**Implementation Details:**
- Mutates state: `self._counter`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `_pickle_thread.<locals>.DummyThread`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L850-L851`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L850-L851) | **Class references:** 1 prod, 0 test

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `FilteredDotExporter`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1317-L1667`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1317-L1667) | **Bases:** `object` | **Class references:** 1 prod, 0 test

#### `FilteredDotExporter.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1318-L1485`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1318-L1485) (168 LOC)

```python
def __init__(self, node, include_nodes=None, graph='digraph', name='tree', options=None, indent=4, nodenamefunc=None, nodeattrfunc=None, edgeattrfunc=None, edgetypefunc=None, maxlevel=None, use_legend: bool=True)
```

**Explanation:** Initializes the custom `anytree.exporter.DotExporter` subclass with node-subset filtering (`include_nodes`) and optional color legend generation (`use_legend`). Precomputes `self.include_node_names` using `get_unique_node_names_func(node)` so both node and edge iterators consistently filter out unvisited rules.

**Contract (Docstring):** Dot Language Exporter.

Args:
    node (Node): start node.

Keyword Args:
    graph: DOT graph type.

    name: DOT graph name.

    options: list of options added to the graph.

    indent (int): number of spaces for indent.

    nodenamefunc: Function to extract node name from `node` object.
                  The function shall accept one `node` object as
                  argument and return the name of it.

    nodeattrfunc: Function to decorate a node with attributes.
                  The function shall accept one `node` object as
                  argument and return the attributes.

    edgeattrfunc: Function to decorate a edge with attributes.
                  The function shall accept two `node` objects as
                  argument. The first the node and the second the child
                  and return the attributes.

    edgetypefunc: Function to which gives the edge type.
                  The function shall accept two `node` objects as
                  argument. The first the node and the second the child
                  and return the edge (i.e. '->').

    maxlevel (int): Limit export to this number of levels.

>>> from anytree import Node
>>> root = Node("root")
>>> s0 = Node("sub0", parent=root, edge=2)
>>> s0b = Node("sub0B", parent=s0, foo=4, edge=109)
>>> s0a = Node("sub0A", parent=s0, edge="")
>>> s1 = Node("sub1", parent=root, edge="")
>>> s1a = Node("sub1A", parent=s1, edge=7)
>>> s1b = Node("sub1B", parent=s1, edge=8)
>>> s1c = Node("sub1C", parent=s1, edge=22)
>>> s1ca = Node("sub1Ca", parent=s1c, edge=42)

> **Note:** If the node names are not unqiue, see :any:`UniqueDotExporter`.

A directed graph:

>>> from anytree.exporter import DotExporter
>>> for line in DotExporter(root):
...     print(line)
digraph tree {
    "root";
    "sub0";
    "sub0B";
    "sub0A";
    "sub1";
    "sub1A";
    "sub1B";
    "sub1C";
    "sub1Ca";
    "root" -> "sub0";
    "root" -> "sub1";
    "sub0" -> "sub0B";
    "sub0" -> "sub0A";
    "sub1" -> "sub1A";
    "sub1" -> "sub1B";
    "sub1" -> "sub1C";
    "sub1C" -> "sub1Ca";
}

The resulting graph:

.. image:: ../static/dotexporter0.png

An undirected graph:

>>> def nodenamefunc(node):
...     return '%s:%s' % (node.name, node.depth)
>>> def edgeattrfunc(node, child):
...     return 'label="%s:%s"' % (node.name, child.name)
>>> def edgetypefunc(node, child):
...     return '--'
        >>> from anytree.exporter import DotExporter
>>> for line in DotExporter(root, graph="graph",
...                             nodenamefunc=nodenamefunc,
...                             nodeattrfunc=lambda node: "shape=box",
...                             edgeattrfunc=edgeattrfunc,
...                             edgetypefunc=edgetypefunc):
...     print(line)
graph tree {
    "root:0" [shape=box];
    "sub0:1" [shape=box];
    "sub0B:2" [shape=box];
    "sub0A:2" [shape=box];
    "sub1:1" [shape=box];
    "sub1A:2" [shape=box];
    "sub1B:2" [shape=box];
    "sub1C:2" [shape=box];
    "sub1Ca:3" [shape=box];
    "root:0" -- "sub0:1" [label="root:sub0"];
    "root:0" -- "sub1:1" [label="root:sub1"];
    "sub0:1" -- "sub0B:2" [label="sub0:sub0B"];
    "sub0:1" -- "sub0A:2" [label="sub0:sub0A"];
    "sub1:1" -- "sub1A:2" [label="sub1:sub1A"];
    "sub1:1" -- "sub1B:2" [label="sub1:sub1B"];
    "sub1:1" -- "sub1C:2" [label="sub1:sub1C"];
    "sub1C:2" -- "sub1Ca:3" [label="sub1C:sub1Ca"];
}

The resulting graph:

.. image:: ../static/dotexporter1.png

To export custom node implementations or :any:`AnyNode`, please provide a proper `nodenamefunc`:

>>> from anytree import AnyNode
>>> root = AnyNode(id="root")
>>> s0 = AnyNode(id="sub0", parent=root)
>>> s0b = AnyNode(id="s0b", parent=s0)
>>> s0a = AnyNode(id="s0a", parent=s0)

>>> from anytree.exporter import DotExporter
>>> for line in DotExporter(root, nodenamefunc=lambda n: n.id):
...     print(line)
digraph tree {
    "root";
    "sub0";
    "s0b";
    "s0a";
    "root" -> "sub0";
    "sub0" -> "s0b";
    "sub0" -> "s0a";
}

**Parameters:**
- `node`
- `include_nodes` = `None`
- `graph` = `'digraph'`
- `name` = `'tree'`
- `options` = `None`
- `indent` = `4`
- `nodenamefunc` = `None`
- `nodeattrfunc` = `None`
- `edgeattrfunc` = `None`
- `edgetypefunc` = `None`
- `maxlevel` = `None`
- `use_legend`: `bool` = `True`

**Implementation Details:**
- Mutates state: `self.edgeattrfunc`, `self.edgetypefunc`, `self.graph`, `self.include_node_names`, `self.include_nodes`, `self.indent`, `self.maxlevel`, `self.name`, `self.node`, `self.nodeattrfunc` ...
- Key calls: `node_name_func`, `get_unique_node_names_func`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `FilteredDotExporter.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1487-L1500`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1487-L1500) (14 LOC)

```python
def __iter__(self)
```

**Explanation:** Implements iteration over generated Graphviz DOT lines by resolving default callbacks (`_default_nodenamefunc`, `_default_nodeattrfunc`, `_default_edgeattrfunc`, `_default_edgetypefunc`) and delegating to `self.__iter(...)`.

**Implementation Details:**
- Key calls: `self.__iter`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `FilteredDotExporter._default_nodenamefunc`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1504-L1505`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1504-L1505) (2 LOC)

```python
@staticmethod
@called_positionally
def _default_nodenamefunc(node)
```

**Explanation:** Static fallback callback returning `node.name` when no custom `nodenamefunc` is provided to `FilteredDotExporter`.

**Parameters:**
- `node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1490 (FilteredDotExporter.__iter__)`

#### `FilteredDotExporter._default_nodeattrfunc`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1509-L1510`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1509-L1510) (2 LOC)

```python
@staticmethod
@called_positionally
def _default_nodeattrfunc(node)
```

**Explanation:** Static fallback callback returning `None` (no extra DOT node attributes) when no `nodeattrfunc` is configured.

**Parameters:**
- `node`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1491 (FilteredDotExporter.__iter__)`

#### `FilteredDotExporter._default_edgeattrfunc`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1514-L1515`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1514-L1515) (2 LOC)

```python
@staticmethod
@called_positionally
def _default_edgeattrfunc(node, child)
```

**Explanation:** Static fallback callback returning `None` (no extra DOT edge attributes) when no `edgeattrfunc` is configured.

**Parameters:**
- `node`
- `child`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1492 (FilteredDotExporter.__iter__)`

#### `FilteredDotExporter._default_edgetypefunc`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1519-L1520`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1519-L1520) (2 LOC)

```python
@staticmethod
@called_positionally
def _default_edgetypefunc(node, child)
```

**Explanation:** Static fallback callback returning the directed edge arrow `'->'` when no custom `edgetypefunc` is passed.

**Parameters:**
- `node`
- `child`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1493 (FilteredDotExporter.__iter__)`

#### `FilteredDotExporter.__iter`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1522-L1556`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1522-L1556) (35 LOC)

```python
def __iter(self, *, indent, nodenamefunc, nodeattrfunc, edgeattrfunc, edgetypefunc)
```

**Explanation:** Core DOT generator yielding the opening graph header, graph options (`__iter_options`), filtered node declarations (`__iter_nodes`), filtered edge declarations (`__iter_edges`), an optional dashed `cluster_legend` subgraph explaining the green/yellow/orange/red/white evaluation color scale when `self.use_legend` is `True`, and the closing `}`.

**Parameters:**
- `indent`
- `nodenamefunc`
- `nodeattrfunc`
- `edgeattrfunc`
- `edgetypefunc`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `legend_dot_graph.splitlines`, `line.strip`, `self.__iter_edges`, `self.__iter_nodes`, `self.__iter_options`, `'{self.graph} {self.name} {{'.format`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1494 (FilteredDotExporter.__iter__)`

#### `FilteredDotExporter.__iter_options`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1558-L1562`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1558-L1562) (5 LOC)

```python
def __iter_options(self, *, indent)
```

**Explanation:** Yields each indented Graphviz graph-level option line from `self.options` if options were supplied.

**Parameters:**
- `indent`

**Implementation Details:**
- Generator function (`yield`s values lazily).

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1524 (FilteredDotExporter.__iter)`

#### `FilteredDotExporter.__iter_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1564-L1578`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1564-L1578) (15 LOC)

```python
def __iter_nodes(self, *, indent, nodenamefunc, nodeattrfunc)
```

**Explanation:** Traverses `PreOrderIter(self.node, maxlevel=self.maxlevel)`, skipping any node whose unique name is not in `self.include_node_names` when filtering is active, and yields escaped DOT node declaration lines with optional `[nodeattr]` brackets.

**Parameters:**
- `indent`
- `nodenamefunc`
- `nodeattrfunc`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `PreOrderIter`, `nodenamefunc`, `nodeattrfunc`, `FilteredDotExporter.esc`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1526 (FilteredDotExporter.__iter)`

#### `FilteredDotExporter.__iter_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1580-L1605`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1580-L1605) (26 LOC)

```python
def __iter_edges(self, *, indent, nodenamefunc, edgeattrfunc, edgetypefunc)
```

**Explanation:** Traverses parent-child pairs via `PreOrderIter(self.node, maxlevel=maxlevel)`, skipping edges where either endpoint is excluded by `self.include_node_names`, and yields escaped DOT edge statements formatted with `edgetype` and optional `[edgeattr]`.

**Parameters:**
- `indent`
- `nodenamefunc`
- `edgeattrfunc`
- `edgetypefunc`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `PreOrderIter`, `nodenamefunc`, `edgeattrfunc`, `edgetypefunc`, `FilteredDotExporter.esc`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1530 (FilteredDotExporter.__iter)`

#### `FilteredDotExporter.to_dotfile`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1607-L1632`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1607-L1632) (26 LOC)

```python
def to_dotfile(self, *, filename)
```

**Explanation:** Writes every DOT line produced by iterating over `self` into `filename` using UTF-8 encoding via `codecs.open`.

**Contract (Docstring):** Write graph to `filename`.

>>> from anytree import Node
>>> root = Node("root")
>>> s0 = Node("sub0", parent=root)
>>> s0b = Node("sub0B", parent=s0)
>>> s0a = Node("sub0A", parent=s0)
>>> s1 = Node("sub1", parent=root)
>>> s1a = Node("sub1A", parent=s1)
>>> s1b = Node("sub1B", parent=s1)
>>> s1c = Node("sub1C", parent=s1)
>>> s1ca = Node("sub1Ca", parent=s1c)

>>> from anytree.exporter import DotExporter
>>> DotExporter(root).to_dotfile(filename="tree.dot")

The generated file should be handed over to the `dot` tool from the
http://www.graphviz.org/ package::

    $ dot tree.dot -T png -o tree.png

**Parameters:**
- `filename`

**Implementation Details:**
- Key calls: `codecs.open`, `file.write`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1720 (render_tree)`

#### `FilteredDotExporter.to_picture`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1634-L1654`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1634-L1654) (21 LOC)

```python
def to_picture(self, *, filename)
```

**Explanation:** Write graph to a temporary file and invoke `dot`.

The output file type is automatically detected from the file suffix.

*`graphviz` needs to be installed, before usage of this method.*

**Parameters:**
- `filename`

**Implementation Details:**
- Key calls: `os.remove`, `logger.warning`, `NamedTemporaryFile`, `dotfile.write`, `('%s\n' % line).encode`, `dotfile.flush`, `check_call`, `os.path.splitext`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1722 (render_tree)`

#### `FilteredDotExporter.to_source`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1656-L1660`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1656-L1660) (5 LOC)

```python
def to_source(self) -> Source
```

**Explanation:** Return the source code of the graph as a Source object.

**Returns:** `Source` — Returns `Source('\n'.join(self), filename=self.name)`.

**Implementation Details:**
- Key calls: `Source`, `'\n'.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1717 (render_tree)`

#### `FilteredDotExporter.esc`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:L1663-L1667`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py#L1663-L1667) (5 LOC)

```python
@staticmethod
def esc(*, value)
```

**Explanation:** Escape Strings.

**Parameters:**
- `value`

**Returns:** Returns `_RE_ESC.sub(lambda m: '\\%s' % m.group(0), six.text_type(value))`.

**Implementation Details:**
- Key calls: `_RE_ESC.sub`, `m.group`, `six.text_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1576 (FilteredDotExporter.__iter_nodes)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1603 (FilteredDotExporter.__iter_edges)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/utils.py:1601 (FilteredDotExporter.__iter_edges)`
