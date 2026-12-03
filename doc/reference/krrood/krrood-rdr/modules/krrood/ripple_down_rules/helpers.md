[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-rdr`)](../../../README.md)

# Module `krrood.ripple_down_rules.helpers`

- **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py) (321 lines)
- **Package / Subpackage:** `krrood/krrood-rdr`
- **Definitions:** 1 classes, 8 top-level functions, 11 total functions/methods (7 active, 0 test-only, 4 unreferenced)

## Overview

Provides execution and method-wrapping helpers for RDR classification: `general_rdr_classify` (fixpoint loop across a `classifiers_dict` feeding newly concluded attributes back into the case until convergence, actively called cross-package by `semantic_digital_twin`'s `world_rdr`), case update helpers (`update_case_with_conclusion_output`, `get_an_updated_case_copy`), method-to-`CaseQuery` builders (`create_case_from_method`, `create_case_query_from_method`), and `MockRDRDecorator`.

## Contents

- **Top-Level Functions:** [`general_rdr_classify`](#general_rdr_classify), [`is_matching`](#is_matching), [`load_or_create_func_rdr_model`](#load_or_create_func_rdr_model), [`update_case_and_conclusions_with_rule_output`](#update_case_and_conclusions_with_rule_output), [`update_case_with_conclusion_output`](#update_case_with_conclusion_output), [`get_an_updated_case_copy`](#get_an_updated_case_copy), [`create_case_from_method`](#create_case_from_method), [`create_case_query_from_method`](#create_case_query_from_method)
- **Classes:** [`MockRDRDecorator`](#class-mockrdrdecorator) (2 methods)

## Top-Level Functions

### `general_rdr_classify`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:L30-L88`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py#L30-L88) (59 LOC)

```python
def general_rdr_classify(classifiers_dict: dict[str, ModuleType | RippleDownRules], case: Any, modify_original_case: bool=False, case_query: CaseQuery | None=None) -> dict[str, Any]
```

**Explanation:** Executes iterative forward-chaining classification across a `classifiers_dict` mapping attribute names to `RippleDownRules` instances or generated classifier modules. Wraps and optionally copies `case`, repeatedly invokes every classifier's `classify(case=case_cp, case_query=case_query)`, merges mutually-exclusive overwrites or multi-class set deltas into `conclusions`, feeds newly derived attributes back into `case_cp` via `update_case_in_case_query`, and terminates once a full pass produces no new conclusions (or immediately for a single mutually-exclusive classifier). Actively called cross-package by `semantic_digital_twin`'s generated `world_rdr.py`.

**Contract (Docstring):** Classify a case by going through all classifiers and adding the categories that are
classified, and then restarting the classification until no more categories can be
added.

**Parameters:**
- `classifiers_dict`: `dict[str, ModuleType | RippleDownRules]` — A dictionary mapping conclusion types to the classifiers that produce them.
- `case`: `Any` — The case to classify.
- `modify_original_case`: `bool` = `False` — Whether to modify the original case or create a copy and modify it.
- `case_query`: `CaseQuery | None` = `None` — The case query to extract metadata from if needed.

**Returns:** `dict[str, Any]` — The categories that the case belongs to.

**Implementation Details:**
- Key calls: `classifiers_dict.items`, `rdr.classify`, `type`, `make_set`, `len`, `set`, `conclusions[attribute_name].update`, `CaseQuery`, `update_case_in_case_query`, `list` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 2, dynamic: 0, tests: 2)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_rdr.py:19 (classify)`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1934 (GeneralRDR._classify)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:2101 (GeneralRDR._get_imports)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_results/datasets_physical_object_is_a_robot/physical_object_is_a_robot_rdr.py:16 (classify)`, `test/krrood_test/test_ripple_down_rules/test_results/datasets_physical_object_select_objects_that_are_parts_of_robot/physical_object_select_objects_that_are_parts_of_robot_rdr.py:18 (classify)`

### `is_matching`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:L91-L110`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py#L91-L110) (20 LOC)

```python
def is_matching(classifier: Callable[[Any], Any], case_query: CaseQuery, pred_cat: dict[str, Any] | None=None) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `classifier`: `Callable[[Any], Any]` — The RDR classifier to check the prediction of.
- `case_query`: `CaseQuery` — The case query to check.
- `pred_cat`: `dict[str, Any] | None` = `None` — The predicted category.

**Returns:** `bool` — Whether the classifier prediction is matching case_query target or not.

**Implementation Details:**
- Key calls: `all`, `calculate_precision_and_recall`, `isinstance`, `classifier`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:394 (RippleDownRules.fit)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:383 (RippleDownRules.fit)`
- Test references: `test/krrood_test/test_ripple_down_rules/conftest.py:144 (drawer_rdr)`, `test/krrood_test/test_ripple_down_rules/test_rdr_world/conftest.py:179 (correct_drawer_rdr)`, `test/krrood_test/test_ripple_down_rules/test_rdr_world/test_rdr_world.py:72 (test_write_drawer_rdr_to_python_file)`

### `load_or_create_func_rdr_model`

- **Kind:** `function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:L113-L131`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py#L113-L131) (19 LOC)

```python
def load_or_create_func_rdr_model(func, model_dir: str, rdr_type: type[RippleDownRules], **rdr_kwargs) -> RippleDownRules
```

**Explanation:** Load the RDR model of the function if it exists, otherwise create a new one.

**Parameters:**
- `func` — The function to load the model for.
- `model_dir`: `str` — The directory where the model is stored.
- `rdr_type`: `type[RippleDownRules]` — The type of the RDR model to load.
- `**rdr_kwargs` — Additional arguments to pass to the RDR constructor in the case of a new model.

**Returns:** `RippleDownRules` — Returns `rdr`.

**Implementation Details:**
- Key calls: `os.path.exists`, `rdr_type.load`, `rdr_type`, `os.path.join`, `get_func_rdr_model_name`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### `update_case_and_conclusions_with_rule_output`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:L134-L157`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py#L134-L157) (24 LOC)

```python
def update_case_and_conclusions_with_rule_output(case: Case, conclusions: set[Any], output: Any, attribute_name: str, conclusion_type: tuple[type, ...], mutually_exclusive: bool)
```

**Explanation:** Updates the case and conclusions with the rule output.

**Parameters:**
- `case`: `Case` — The case to update.
- `conclusions`: `set[Any]` — The current conclusions of the case.
- `output`: `Any` — The output of the rule.
- `attribute_name`: `str` — The name of the attribute to update.
- `conclusion_type`: `tuple[type, ...]` — The type of the conclusion to update.
- `mutually_exclusive`: `bool` — Whether the rule belongs to a mutually exclusive RDR.

**Implementation Details:**
- Key calls: `len`, `conclusions.update`, `update_case_with_conclusion_output`, `make_set`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1662 (MultiClassRDR._get_types_to_import)`

### `update_case_with_conclusion_output`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:L160-L187`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py#L160-L187) (28 LOC)

```python
def update_case_with_conclusion_output(case: Case, output: Iterable[Any], attribute_name: str, conclusion_type: tuple[type, ...], mutually_exclusive: bool) -> set[Any]
```

**Explanation:** Applies a single rule's conclusion `output` onto `case` for `attribute_name` only when it introduces values not already present (`make_set(output) - make_set(getattr(case, attribute_name, []))`). Constructs a temporary `CaseQuery`, normalizes non-dict outputs into `{attribute_name: output}`, delegates the typed mutation to `update_case_in_case_query`, and returns the set of newly added conclusion values.

**Parameters:**
- `case`: `Case` — The case to update.
- `output`: `Iterable[Any]` — The output of the conclusion to add to the case.
- `attribute_name`: `str` — The name of the attribute to update.
- `conclusion_type`: `tuple[type, ...]` — The type of the conclusion to update.
- `mutually_exclusive`: `bool` — Whether the rule belongs to a mutually exclusive RDR.

**Returns:** `set[Any]` — Whether the case was updated or not.

**Implementation Details:**
- Key calls: `update_case_in_case_query`, `isinstance`, `CaseQuery`, `len`, `make_set`, `getattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:153 (update_case_and_conclusions_with_rule_output)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1545 (MultiClassRDR._classify)`

### `get_an_updated_case_copy`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:L190-L216`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py#L190-L216) (27 LOC)

```python
def get_an_updated_case_copy(case: Case, conclusion: Callable, attribute_name: str, conclusion_type: tuple[type, ...], mutually_exclusive: bool) -> Case
```

**Explanation:** Non-destructively evaluates `conclusion` on a copy of `case` (via `copy_case`), writes the evaluated output onto that copy through `update_case_in_case_query`, and returns the updated copy without mutating the caller's original case.

**Parameters:**
- `case`: `Case` — The case to copy and update.
- `conclusion`: `Callable` — The conclusion to add to the case.
- `attribute_name`: `str` — The name of the attribute to update.
- `conclusion_type`: `tuple[type, ...]` — The type of the conclusion to update.
- `mutually_exclusive`: `bool` — Whether the rule belongs to a mutually exclusive RDR.

**Returns:** `Case` — A copy of the case updated with the given conclusion.

**Implementation Details:**
- Key calls: `update_case_in_case_query`, `isinstance`, `conclusion`, `CaseQuery`, `copy_case`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1662 (MultiClassRDR._get_types_to_import)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rules.py:142 (Rule.get_an_updated_case_copy)`

### `create_case_from_method`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:L219-L235`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py#L219-L235) (17 LOC)

```python
def create_case_from_method(func: Callable, func_output: dict[str, Any], *args, **kwargs) -> tuple[Case, dict[str, Any]]
```

**Explanation:** Create a Case from the function and its arguments.

**Parameters:**
- `func`: `Callable` — The function to create a case from.
- `func_output`: `dict[str, Any]` — A dictionary containing the output of the function, where the key is the output name.
- `*args` — The positional arguments of the function.
- `**kwargs` — The keyword arguments of the function.

**Returns:** `tuple[Case, dict[str, Any]]` — A Case object representing the case.

**Implementation Details:**
- Key calls: `Case`, `id`, `get_func_rdr_model_name`, `case_dict.update`, `get_method_args_as_dict`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:252 (MockRDRDecorator.decorator.wrapper)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:286 (create_case_query_from_method)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:185 (RDRDecorator.decorator.wrapper)`

### `create_case_query_from_method`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:L260-L321`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py#L260-L321) (62 LOC)

```python
def create_case_query_from_method(func: Callable, func_output: dict[str, Any], output_type: Sequence[type], mutual_exclusive: bool, func_args: tuple[Any, ...], func_kwargs: dict[str, Any], case: Case | None=None, case_dict: dict[str, Any] | None=None) -> CaseQuery
```

**Explanation:** Builds a function-backed `CaseQuery` from a wrapped callable `func`, its captured `func_output`, `output_type`, `mutual_exclusive` flag, and call arguments. Constructs `(case, case_dict)` via `create_case_from_method` if omitted, merges `func.__globals__` and `case_dict` into `scope`, resolves parameter and return type hints via `get_type_hints` (falling back to `inspect.signature` plus `eval` over `output_type` names on `NameError`), adds `{output_name: Union[tuple(output_type)]}`, and returns the populated `CaseQuery(is_function=True)`.

**Contract (Docstring):** Create a CaseQuery from the function and its arguments.

**Parameters:**
- `func`: `Callable` — The function to create a case from.
- `func_output`: `dict[str, Any]` — The output of the function as a dictionary, where the key is the output name.
- `output_type`: `Sequence[type]` — The type of the output as a sequence of types.
- `mutual_exclusive`: `bool` — If True, the output types are mutually exclusive.
- `func_args`: `tuple[Any, ...]` — The positional arguments of the function.
- `func_kwargs`: `dict[str, Any]` — The keyword arguments of the function.
- `case`: `Case | None` = `None` — The case to create.
- `case_dict`: `dict[str, Any] | None` = `None` — The dictionary of the case.

**Returns:** `CaseQuery` — A CaseQuery object representing the case.

**Implementation Details:**
- Key calls: `CaseQuery`, `tuple`, `func_args_type_hints.update`, `list`, `func_output.keys`, `get_type_hints`, `inspect.signature(func).parameters.items`, `inspect.signature`, `scope.update`, `types_dict.keys` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 2)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:196 (RDRDecorator.decorator.wrapper.fit)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_template_file_creator.py:98 (test_rdr_decorator_func_name)`, `test/krrood_test/test_ripple_down_rules/test_template_file_creator.py:112 (test_rdr_decorator_func_name)`

## Classes

### Class `MockRDRDecorator`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:L238-L257`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py#L238-L257) | **Class references:** 0 prod, 0 test

#### `MockRDRDecorator.__init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:L239-L240`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py#L239-L240) (2 LOC)

```python
def __init__(self, models_dir: str)
```

**Explanation:** Initializes a `MockRDRDecorator` with the root `models_dir` path where pre-generated standalone RDR classifier modules reside.

**Parameters:**
- `models_dir`: `str`

**Implementation Details:**
- Mutates state: `self.models_dir`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `MockRDRDecorator.decorator`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:L243-L257`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py#L243-L257) (15 LOC)

```python
@called_positionally
def decorator(self, func: Callable) -> Callable
```

**Explanation:** Returns a `@wraps(func)` wrapper that bypasses live `GeneralRDR` orchestration to import and call a generated `*_rdr.py` module directly. Currently unreferenced in production code.

**Parameters:**
- `func`: `Callable`

**Returns:** `Callable`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `MockRDRDecorator.decorator.<locals>.wrapper`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:L245-L255`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py#L245-L255) (11 LOC)

```python
@wraps(func)
def wrapper(*args, **kwargs) -> Any | None
```

**Explanation:** Inner closure of `MockRDRDecorator.decorator` that resolves the generated model file path from `get_func_rdr_model_name`, imports the module, executes `func(*args, **kwargs)`, wraps inputs and output into a `Case` via `create_case_from_method`, and returns `rdr.classify(case)`. Currently unreferenced.

**Parameters:**
- `*args`
- `**kwargs`

**Returns:** `Any | None`

**Implementation Details:**
- Key calls: `rdr.classify`, `create_case_from_method`, `func`, `importlib.import_module`, `os.path.join`, `get_func_rdr_model_name`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `decorator` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
