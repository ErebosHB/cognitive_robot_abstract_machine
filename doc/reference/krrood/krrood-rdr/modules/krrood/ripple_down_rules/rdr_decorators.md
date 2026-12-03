[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-rdr`)](../../../README.md)

# Module `krrood.ripple_down_rules.rdr_decorators`

- **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py) (271 lines)
- **Package / Subpackage:** `krrood/krrood-rdr`
- **Definitions:** 1 classes, 0 top-level functions, 6 total functions/methods (3 active, 0 test-only, 3 unreferenced)

## Overview

Implements `RDRDecorator`, a dataclass decorator that wraps any Python function or method with a `GeneralRDR` model persisted under `models_dir`. Captures function arguments and return values into a `Case`, optionally fits rules interactively or via a custom `Expert`/`fitting_decorator`, or dispatches directly to either the in-memory `GeneralRDR` or its generated standalone Python `classify` module.

> **Module docstring:** This file contains decorators for the RDR (Ripple Down Rules) framework.

Where each type of RDR has a decorator that can be used with any python function such
that this function can benefit from the incremental knowledge acquisition of the RDRs.

## Contents

- **Classes:** [`RDRDecorator`](#class-rdrdecorator) (4 methods)

## Classes

### Class `RDRDecorator`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:L32-L271`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py#L32-L271) | **Decorators:** `@dataclass(kw_only=True, unsafe_hash=True)` | **Class references:** 1 prod, 4 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `models_dir` | `str` | *(required)* | The directory to save the RDR models in. |
| `output_type` | `tuple[type, ...]` | *(required)* | The type(s) of the output produced by the RDR model (The type(s) of the queried attribute). |
| `mutual_exclusive` | `bool` | *(required)* | Whether the queried attribute is mutually exclusive (i.e. allows for only one possible value) or not. |
| `fit` | `bool` | `field(default=True)` | Whether to run in fitting mode and prompt the expert or just classify using existing rules. |
| `expert` | `Expert \| None` | `field(default=None)` | The expert instance, this is used by the rdr to prompt for answers. |
| `update_existing_rules` | `bool` | `field(default=True)` | When in fitting mode, whether to ask for answers for existing rules as well or not. |
| `package_name` | `str \| None` | `field(default=None)` | The name of the user python package where the RDR model will be saved, this is useful for generating relative imports in the generated rdr model files. |
| `use_generated_classifier` | `bool` | `field(default=False)` | Whether to use the generated classifier files of the rdr model instead of the RDR instance itself, this is useful when you want to debug inside the rules. |
| `ask_now` | `Callable[dict[str, Any], bool]` | `field(default=lambda _: False)` | A user provided callable function that outputs a boolean indicating when to ask the expert for an answer.  The input to the `ask_now` function is a dictionary with the original function arguments, while arguments like `self` and `cls` are passed as a special key `self_` or `cls_` respectively. |
| `ask_now_target` | `Any \| None` | `field(default=None)` | A target for the case that triggers the ask now function. |
| `fitting_decorator` | `Callable \| None` | `field(default=lambda f: f)` | A user provided decorator that wraps the `py:meth:ripple_down_rules.rdr.RippleDownRules.fit_case` method which is used when in fitting mode, this is useful when you want special logic pre and post the fitting operation, you can for example freeze your system during fitting such that you have a stable state that you can query and use while writing and testing your answer/rule. |
| `generate_dot_file` | `bool` | `field(default=False)` | Whether to generate a dynamic dot file representing the state of the rule tree each time the rdr is queried, showing which rules fired and which rules didn't get evaluated, ...etc. |
| `regenerate_model` | `bool` | `field(default=False)` | Whether to regenerate the rdr model from scratch or not, this is useful when rdr package has been updated. |
| `model_name` | `str \| None` | `field(default=None)` | The name of the rdr model, this gets auto generated from the function signature and the class/file it is contained in. |
| `rdr` | `GeneralRDR` | `field(init=False, default=None)` | The ripple down rules instance of the decorator class. |
| `parsed_output_type` | `list[type]` | `field(init=False, default_factory=list)` | The output of a post processing done on the output types, for example converting typing module types (i.e. type hints) to python types. |
| `origin_type` | `type \| None` | `field(init=False, default=None)` | The origin of the type hint of the attribute, useful in the case of not mutually exclusive attributes to map the result to the specified container type (e.g. a list instead of a set which is the default container type for rdr output). |
| `output_name` | `str` | `field(init=False, default='output_')` | This is used to refer to the output value of the decorated function, this is used as part of the case as input to the rdr model, but is never used in the rule logic to prevent cycles from happening.  The correct way to use the output of an rdr is through refinement rules which happens automatically by the rdr prompting for refinements. |
| `_not_none_output_found` | `bool` | `field(init=False, default=False)` | This is a flag that indicates that a not None output for the rdr has been inferred, this is used to update the generated dot file if it is set to `True`. |
| `generated_classifier` | `Callable \| None` | `field(init=False, default=None)` | The generated classifier file of the rdr model, this is used when `use_generated_classifier` is set to `True`. |

#### `RDRDecorator.decorator`

- **Kind:** `method` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:L163-L250`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py#L163-L250) (88 LOC)

```python
@called_positionally
def decorator(self, func: Callable) -> Callable
```

**Explanation:** Decorator entry point (`@called_positionally`) returning a `@wraps(func)` closure that attaches an incremental `GeneralRDR` classifier to `func`, storing `wrapper._rdr_decorator_instance = self` for external inspection and test control. Currently unreferenced in production code.

**Parameters:**
- `func`: `Callable`

**Returns:** `Callable`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `RDRDecorator.decorator.<locals>.wrapper`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:L166-L246`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py#L166-L246) (81 LOC)

```python
@wraps(func)
def wrapper(*args, **kwargs) -> Any | None
```

**Explanation:** Runtime interception closure returned by `RDRDecorator.decorator` that fills missing default kwargs, lazily resolves `origin_type`, `parsed_output_type`, and loads/initializes `self.rdr`, executes the wrapped `func`, builds a `Case` via `create_case_from_method`, and either invokes the local `fit()` closure (when `self.fit` is active), calls the generated standalone classifier (`use_generated_classifier`), or classifies with `self.rdr.classify` (optionally exporting DOT files). Returns the concluded attribute (coerced to `list` when `origin_type == list`) or falls back to `func_output`.

**Parameters:**
- `*args`
- `**kwargs`

**Returns:** `Any | None`

**Implementation Details:**
- Mutates state: `self._not_none_output_found`, `self.generated_classifier`, `self.origin_type`, `self.parsed_output_type`
- Key calls: `make_list`, `fit`, `os.path.join`, `self.rdr.get_rdr_classifier_from_python_file`, `self.generated_classifier`, `self.rdr.classify`, `self.rdr.get_evaluated_rule_tree`, `len`, `self.rdr.render_evaluated_rule_tree`, `create_case_from_method` (+6 more)

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `decorator` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

##### `RDRDecorator.decorator.wrapper.<locals>.fit`

- **Kind:** `nested_function` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:L190-L213`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py#L190-L213) (24 LOC)

```python
@self.fitting_decorator
def fit()
```

**Explanation:** Inner closure wrapped by `self.fitting_decorator` inside `RDRDecorator` that lazily creates a `Human` expert saving to `{models_dir}/{model_name}/expert_answers`, constructs a `CaseQuery` via `create_case_query_from_method`, and runs `self.rdr.fit_case` with the decorator's `update_existing_rules`, `ask_now`, and `ask_now_target` settings.

**Implementation Details:**
- Mutates state: `self.expert`
- Key calls: `self.rdr.fit_case`, `create_case_query_from_method`, `Human`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — Local helper inside unreferenced function `decorator.wrapper` (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RDRDecorator.initialize_rdr_model_name_and_load`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:L252-L256`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py#L252-L256) (5 LOC)

```python
def initialize_rdr_model_name_and_load(self, *, func: Callable) -> None
```

**Explanation:** Computes `self.model_name` from `func` via `get_func_rdr_model_name(func, include_file_name=True)`, calls `self.load()` to initialize or reload `self.rdr`, and re-emits the Python files immediately if `self.regenerate_model` is `True`.

**Parameters:**
- `func`: `Callable`

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.model_name`
- Key calls: `self.rdr.save`, `self.load`, `get_func_rdr_model_name`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:181 (RDRDecorator.decorator.wrapper)`

#### `RDRDecorator.parse_output_type`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:L258-L265`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py#L258-L265) (8 LOC)

```python
def parse_output_type(self, *args, func: Callable, output_type: Any) -> list[type]
```

**Explanation:** Normalizes `output_type` via `make_set` and resolves each element—including `Self` and string forward references—into concrete Python types using `get_arg_type_of_function_output` scoped to `func`, `*args`, and `self.package_name`.

**Parameters:**
- `*args`
- `func`: `Callable`
- `output_type`: `Any`

**Returns:** `list[type]`

**Implementation Details:**
- Key calls: `make_set`, `get_arg_type_of_function_output`, `parsed_output_type.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:174 (RDRDecorator.decorator.wrapper)`

#### `RDRDecorator.load`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:L267-L271`](../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py#L267-L271) (5 LOC)

```python
def load(self)
```

**Explanation:** Load the RDR model from the specified directory, otherwise create a new one.

**Implementation Details:**
- Mutates state: `self.rdr`
- Key calls: `GeneralRDR`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr_decorators.py:254 (RDRDecorator.initialize_rdr_model_name_and_load)`
