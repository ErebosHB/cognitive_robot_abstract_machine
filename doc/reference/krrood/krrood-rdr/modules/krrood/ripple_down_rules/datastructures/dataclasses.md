[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-rdr`)](../../../../README.md)

# Module `krrood.ripple_down_rules.datastructures.dataclasses`

- **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py) (421 lines)
- **Package / Subpackage:** `krrood/krrood-rdr`
- **Definitions:** 3 classes, 0 top-level functions, 26 total functions/methods (24 active, 0 test-only, 2 unreferenced)

## Overview

Defines core RDR query and conclusion dataclasses: `CaseQuery` (bundling the case, target attribute name, resolved type hints, mutual exclusivity, scope, conditions, target expression, and owning `RippleDownRules` reference), `CaseConf` (factory wrapper for constructing test/domain cases), and `RDRConclusion` (transparent attribute-forwarding proxy that inspects the call stack to detect usage inside `CallableExpression.__call__`).

## Contents

- **Classes:** [`CaseQuery`](#class-casequery) (20 methods), [`CaseConf`](#class-caseconf) (1 methods), [`RDRConclusion`](#class-rdrconclusion) (5 methods)

## Classes

### Class `CaseQuery`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L41-L344`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L41-L344) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 50 prod, 50 test

This is a dataclass that represents an attribute of an object and its target value. If attribute name is
not provided, it will be inferred from the attribute itself or from the attribute type or from the target value,
depending on what is provided.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `original_case` | `Any` | *(required)* | The case that the attribute belongs to. |
| `attribute_name` | `str` | *(required)* | The name of the attribute. |
| `_attribute_types` | `tuple[type, ...]` | *(required)* | The type(s) of the attribute. |
| `mutually_exclusive` | `bool` | *(required)* | Whether the attribute can only take one value (i.e. True) or multiple values (i.e. False). |
| `_target` | `CallableExpression \| None` | `None` | The relational target (the evaluatable conclusion of the rule) which is a callable expression that varies with  the case. |
| `default_value` | `Any \| None` | `None` | The default value of the attribute. This is used when the target value is not provided. |
| `scope` | `dict[str, Any] \| None` | `field(default_factory=lambda: inspect.currentframe().f_back.f_back.f_globals)` | The global scope of the case query. This is used to evaluate the conditions and prediction, and is what is available to the user when they are prompted for input. If it is not provided, it will be set to the global scope of the caller. |
| `_case` | `Case \| SQLTable \| None` | `None` | The created case from the original case that the attribute belongs to. |
| `_target_value` | `Any \| None` | `None` | The target value of the case query. (This is the result of the target expression evaluation on the case.) |
| `conditions` | `CallableExpression \| None` | `None` | The conditions that must be satisfied for the target value to be valid. |
| `is_function` | `bool` | `False` | Whether the case is a dict representing the arguments of an actual function or not, most likely means it came from RDRDecorator, the the rdr takes function arguments and outputs the function output. |
| `function_args_type_hints` | `dict[str, type] \| None` | `None` | The type hints of the function arguments. This is used to recreate the function signature. |
| `rdr` | `RippleDownRules \| None` | `None` | The Ripple Down Rules that was used to answer the case query. |

#### `CaseQuery.render_rule_tree`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L107-L112`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L107-L112) (6 LOC)

```python
def render_rule_tree(self, *, filepath: str | None=None, view: bool=False)
```

**Explanation:** Exports and optionally opens the Graphviz diagram of `self.rdr.start_rule` via `render_tree(..., use_dot_exporter=True)` whenever `self.rdr` is attached, returning early if no RDR is bound. Backing implementation for the `%show_rule_tree` IPython magic.

**Parameters:**
- `filepath`: `str | None` = `None`
- `view`: `bool` = `False`

**Implementation Details:**
- Key calls: `render_tree`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/ipython_custom_shell.py:82 (MyMagics.show_rule_tree)`

#### `CaseQuery.current_value_str`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L115-L120`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L115-L120) (6 LOC)

```python
@property
def current_value_str(self)
```

**Explanation:** Formats an ANSI-colored terminal summary line displaying `self.name`, its resolved type string `self.core_attribute_type_str`, and `self.current_value` using `colorama`. Used in interactive shell headers, `%current_value`, and AI prompts.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py:172 (UserPrompt.build_prompt_str_for_ai)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py:190 (UserPrompt.construct_prompt_str_for_shell)`

#### `CaseQuery.current_value`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L123-L143`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L123-L143) (21 LOC)

```python
@property
def current_value(self) -> Any
```

**Explanation:** Computes and returns the `current_value` value via `list, make_list, isinstance, getattr`.

**Returns:** `Any` — The current value of the attribute.

**Implementation Details:**
- Key calls: `list`, `make_list`, `isinstance`, `getattr`, `hasattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 4, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:119 (CaseQuery.current_value_str)`

#### `CaseQuery.case_type`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L146-L166`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L146-L166) (21 LOC)

```python
@property
def case_type(self) -> type
```

**Explanation:** Computes and returns the `case_type` value via `self.function_args_type_hints.items, tuple, isinstance, type`.

**Returns:** `type` — The type of the case that the attribute belongs to.

**Implementation Details:**
- Key calls: `self.function_args_type_hints.items`, `tuple`, `isinstance`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 12, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:492 (RippleDownRules.fit_case)`

#### `CaseQuery.case`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L169-L179`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L169-L179) (11 LOC)

```python
@property
def case(self) -> Any
```

**Explanation:** Computes and returns the `case` value via `isinstance, create_case`.

**Returns:** `Any` — The case that the attribute belongs to.

**Implementation Details:**
- Mutates state: `self._case`
- Key calls: `isinstance`, `create_case`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (29 sites) (cross-pkg: 0, intra-pkg: 29, dynamic: 9, tests: 9)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:127 (CaseQuery.current_value)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:130 (CaseQuery.current_value)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:269 (CaseQuery.case_name)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:267 (CaseQuery.case_name)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:268 (CaseQuery.case_name)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:312 (CaseQuery.update_target_value)` (+23 more)
- Test references: `test/krrood_test/test_ripple_down_rules/test_helpers/helpers.py:89 (get_fit_scrdr)`, `test/krrood_test/test_ripple_down_rules/test_helpers/helpers.py:139 (get_fit_mcrdr)`, `test/krrood_test/test_ripple_down_rules/test_on_mutagenic.py:233 (get_two_molecules_model)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:297 (TestRDR.test_write_scrdr_no_targets_to_python_file)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:528 (TestRDR.test_fit_mcrdr_stop_only)` (+4 more)

#### `CaseQuery.case[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L182-L188`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L182-L188) (7 LOC)

```python
@case.setter
def case(self, value: Any)
```

**Explanation:** Set the case that the attribute belongs to.

**Parameters:**
- `value`: `Any`

**Implementation Details:**
- Mutates state: `self._case`
- Key calls: `isinstance`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (29 sites) (cross-pkg: 0, intra-pkg: 29, dynamic: 9, tests: 9)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:127 (CaseQuery.current_value)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:130 (CaseQuery.current_value)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:269 (CaseQuery.case_name)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:267 (CaseQuery.case_name)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:268 (CaseQuery.case_name)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:312 (CaseQuery.update_target_value)` (+23 more)
- Test references: `test/krrood_test/test_ripple_down_rules/test_helpers/helpers.py:89 (get_fit_scrdr)`, `test/krrood_test/test_ripple_down_rules/test_helpers/helpers.py:139 (get_fit_mcrdr)`, `test/krrood_test/test_ripple_down_rules/test_on_mutagenic.py:233 (get_two_molecules_model)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:297 (TestRDR.test_write_scrdr_no_targets_to_python_file)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:528 (TestRDR.test_fit_mcrdr_stop_only)` (+4 more)

#### `CaseQuery.attribute_type_hint`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L191-L204`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L191-L204) (14 LOC)

```python
@property
def attribute_type_hint(self) -> str
```

**Explanation:** Computes and returns the `attribute_type_hint` value via `len, ', '.join`.

**Returns:** `str` — The type hint of the attribute as a typing object.

**Implementation Details:**
- Key calls: `len`, `', '.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/template_file_creator.py:211 (TemplateFileCreator.get_output_type_hint)`

#### `CaseQuery.core_attribute_type_str`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L207-L211`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L207-L211) (5 LOC)

```python
@property
def core_attribute_type_str(self) -> str
```

**Explanation:** Read-only property returning `','.join([t.__name__ for t in self.core_attribute_type])`.

**Returns:** `str` — The names of the core types of the attribute.

**Implementation Details:**
- Key calls: `','.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:118 (CaseQuery.current_value_str)`

#### `CaseQuery.core_attribute_type`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L214-L218`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L214-L218) (5 LOC)

```python
@property
def core_attribute_type(self) -> tuple[type, ...]
```

**Explanation:** Read-only property returning `tuple((t for t in self.attribute_type if t not in (set, list)))`.

**Returns:** `tuple[type, ...]` — The core type of the attribute.

**Implementation Details:**
- Key calls: `tuple`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:141 (CaseQuery.current_value)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:200 (CaseQuery.attribute_type_hint)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:197 (CaseQuery.attribute_type_hint)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:195 (CaseQuery.attribute_type_hint)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:211 (CaseQuery.core_attribute_type_str)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:323 (AI.get_output_type_class_source)` (+5 more)
- Test references: `test/krrood_test/test_ripple_down_rules/test_rdr_world/conftest.py:123 (possibilities_rdr_verification)`

#### `CaseQuery.attribute_type`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L221-L245`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L221-L245) (25 LOC)

```python
@property
def attribute_type(self) -> tuple[type, ...]
```

**Explanation:** Property that normalizes and expands `self._attribute_types` into a flat `tuple[type, ...]` suitable for runtime return-type validation. Unpacks generic typing origins (`list`, `set`, `tuple`, `type`, `Union`, `dict` value types) via `get_origin_and_args_from_type_hint`, maps typing aliases via `typing_to_python_type`, and appends `set` and `list` automatically when `self.mutually_exclusive` is `False`.

**Returns:** `tuple[type, ...]` — The type of the attribute.

**Implementation Details:**
- Mutates state: `self._attribute_types`
- Key calls: `tuple`, `make_list`, `get_origin_and_args_from_type_hint`, `att_types.add`, `att_types.update`, `make_set`, `len`, `typing_to_python_type`, `set`, `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 1, tests: 2)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:218 (CaseQuery.core_attribute_type)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:282 (CaseQuery.target)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:333 (CaseQuery.__copy__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:502 (Human.ask_for_conclusion)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:518 (RippleDownRules.fit_case)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py:84 (UserPrompt.prompt_user_for_expression)` (+2 more)
- Test references: `test/krrood_test/dataset/expression_stand_ins.py:56 (AssignedVariableStandIn._as_assigned_variable_)`, `test/krrood_test/test_eql/test_causal/test_cause.py:88 (test_new_kind_of_assigned_value_is_told_the_attribute_type)`

#### `CaseQuery.attribute_type[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L248-L252`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L248-L252) (5 LOC)

```python
@attribute_type.setter
def attribute_type(self, value: type)
```

**Explanation:** Set the type of the attribute.

**Parameters:**
- `value`: `type`

**Implementation Details:**
- Mutates state: `self._attribute_types`
- Key calls: `tuple`, `make_list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 1, tests: 2)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:218 (CaseQuery.core_attribute_type)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:282 (CaseQuery.target)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:333 (CaseQuery.__copy__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:502 (Human.ask_for_conclusion)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:518 (RippleDownRules.fit_case)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py:84 (UserPrompt.prompt_user_for_expression)` (+2 more)
- Test references: `test/krrood_test/dataset/expression_stand_ins.py:56 (AssignedVariableStandIn._as_assigned_variable_)`, `test/krrood_test/test_eql/test_causal/test_cause.py:88 (test_new_kind_of_assigned_value_is_told_the_attribute_type)`

#### `CaseQuery.name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L255-L259`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L255-L259) (5 LOC)

```python
@property
def name(self)
```

**Explanation:** Read-only property returning `f'{self.case_name}.{self.attribute_name}'`.

**Returns:** The name of the case query.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (6 sites) (cross-pkg: 0, intra-pkg: 6, dynamic: 30, tests: 7)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:117 (CaseQuery.current_value_str)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:317 (CaseQuery.__str__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:319 (CaseQuery.__str__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py:101 (UserPrompt.prompt_user_for_expression)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py:139 (UserPrompt.prompt_user_about_case)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/user_interface/prompt.py:170 (UserPrompt.build_prompt_str_for_ai)`
- Test references: `test/krrood_test/test_ripple_down_rules/test_object_diagram.py:16 (Person.__init__)`, `test/krrood_test/test_ripple_down_rules/test_on_mutagenic.py:22 (Element.__repr__)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:122 (TestRDR.test_read_scrdr_tree)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:167 (TestRDR.test_read_mcrdr_tree)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:165 (TestRDR.test_read_mcrdr_tree)` (+2 more)

#### `CaseQuery.case_name`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L262-L270`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L262-L270) (9 LOC)

```python
@property
def case_name(self) -> str
```

**Explanation:** Read-only property returning `self.case._name if isinstance(self.case, Case) else self.case.__class__.__name__`.

**Returns:** `str` — The name of the case.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 7, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:259 (CaseQuery.name)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:368 (AI.get_prompt_for_ai)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:495 (RippleDownRules.fit_case)`

#### `CaseQuery.target`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L273-L286`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L273-L286) (14 LOC)

```python
@property
def target(self) -> CallableExpression | None
```

**Explanation:** Read-only property returning `self._target`.

**Returns:** `CallableExpression | None` — The target expression of the attribute.

**Implementation Details:**
- Mutates state: `self._target`
- Key calls: `isinstance`, `CallableExpression`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (15 sites) (cross-pkg: 0, intra-pkg: 15, dynamic: 5, tests: 6)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:314 (CaseQuery.update_target_value)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:312 (CaseQuery.update_target_value)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:311 (CaseQuery.update_target_value)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:319 (CaseQuery.__str__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:335 (CaseQuery.__copy__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:533 (Human.ask_for_conclusion)` (+9 more)
- Test references: `test/krrood_test/test_ripple_down_rules/test_relational_rdr.py:59 (RelationalRDRTestCase.setUpClass)`, `test/krrood_test/test_ripple_down_rules/test_relational_rdr.py:83 (RelationalRDRTestCase.test_classify_scrdr)`, `test/krrood_test/test_ripple_down_rules/test_relational_rdr.py:109 (RelationalRDRTestCase.test_parse_relational_conclusions)`, `test/krrood_test/test_ripple_down_rules/test_relational_rdr_alchemy.py:181 (RelationalRDRTestCase.setUpClass)`, `test/krrood_test/test_ripple_down_rules/test_relational_rdr_alchemy.py:216 (RelationalRDRTestCase.test_classify_scrdr)` (+1 more)

#### `CaseQuery.target[setter]`

- **Kind:** `property_setter` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L289-L296`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L289-L296) (8 LOC)

```python
@target.setter
def target(self, value: CallableExpression | None)
```

**Explanation:** Set the target expression of the attribute.

**Parameters:**
- `value`: `CallableExpression | None`

**Implementation Details:**
- Mutates state: `self._target`
- Key calls: `self.update_target_value`, `isinstance`, `ValueError`
- Raises: `ValueError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (15 sites) (cross-pkg: 0, intra-pkg: 15, dynamic: 5, tests: 6)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:314 (CaseQuery.update_target_value)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:312 (CaseQuery.update_target_value)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:311 (CaseQuery.update_target_value)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:319 (CaseQuery.__str__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:335 (CaseQuery.__copy__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:533 (Human.ask_for_conclusion)` (+9 more)
- Test references: `test/krrood_test/test_ripple_down_rules/test_relational_rdr.py:59 (RelationalRDRTestCase.setUpClass)`, `test/krrood_test/test_ripple_down_rules/test_relational_rdr.py:83 (RelationalRDRTestCase.test_classify_scrdr)`, `test/krrood_test/test_ripple_down_rules/test_relational_rdr.py:109 (RelationalRDRTestCase.test_parse_relational_conclusions)`, `test/krrood_test/test_ripple_down_rules/test_relational_rdr_alchemy.py:181 (RelationalRDRTestCase.setUpClass)`, `test/krrood_test/test_ripple_down_rules/test_relational_rdr_alchemy.py:216 (RelationalRDRTestCase.test_classify_scrdr)` (+1 more)

#### `CaseQuery.target_value`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L299-L305`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L299-L305) (7 LOC)

```python
@property
def target_value(self) -> Any
```

**Explanation:** Read-only property returning `self._target_value`.

**Returns:** `Any` — The target value of the case query.

**Implementation Details:**
- Key calls: `self.update_target_value`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 0, tests: 8)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:339 (CaseQuery.__copy__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:399 (Human.ask_for_conditions)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:108 (is_matching)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1336 (SingleClassRDR._fit_case)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1569 (MultiClassRDR._fit_case)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/rdr.py:1712 (MultiClassRDR.stop_wrong_conclusion_else_add_it)` (+2 more)
- Test references: `test/krrood_test/test_ripple_down_rules/test_helpers/helpers.py:90 (get_fit_scrdr)`, `test/krrood_test/test_ripple_down_rules/test_helpers/helpers.py:140 (get_fit_mcrdr)`, `test/krrood_test/test_ripple_down_rules/test_on_mutagenic.py:237 (get_two_molecules_model)`, `test/krrood_test/test_ripple_down_rules/test_on_mutagenic.py:235 (get_two_molecules_model)`, `test/krrood_test/test_ripple_down_rules/test_rdr.py:529 (TestRDR.test_fit_mcrdr_stop_only)` (+3 more)

#### `CaseQuery.update_target_value`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L307-L314`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L307-L314) (8 LOC)

```python
def update_target_value(self)
```

**Explanation:** Update the target value of the case query.

**Implementation Details:**
- Mutates state: `self._target_value`
- Key calls: `isinstance`, `self.target`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:296 (CaseQuery.target)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:304 (CaseQuery.target_value)`

#### `CaseQuery.__str__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L316-L324`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L316-L324) (9 LOC)

```python
def __str__(self)
```

**Explanation:** Returns a three-line human-readable summary of the `CaseQuery` showing its qualified `name`, `Target` expression (or `'?'`), and `Conditions` expression (or `'?'`).

**Implementation Details:**
- Key calls: `'\n'.join`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:327 (CaseQuery.__repr__)`

#### `CaseQuery.__repr__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L326-L327`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L326-L327) (2 LOC)

```python
def __repr__(self)
```

**Explanation:** Delegates `repr(case_query)` directly to `self.__str__()` so case queries print identically in logs and tracebacks.

**Implementation Details:**
- Key calls: `self.__str__`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CaseQuery.__copy__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L329-L344`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L329-L344) (16 LOC)

```python
def __copy__(self)
```

**Explanation:** Creates a shallow copy of the `CaseQuery` while safely copying its mutable `self.case` through `copy_case(self.case)` and preserving `original_case`, resolved `attribute_type`, `scope`, `conditions`, `target`, function metadata, and `rdr` reference. Used before speculative classification inside `RippleDownRules.fit_case` and `GeneralRDR._fit_case`.

**Implementation Details:**
- Key calls: `CaseQuery`, `copy_case`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-random-events/src/krrood/random_events/polytope.py:154 (Polytope.copy)`

### Class `CaseConf`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L348-L352`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L348-L352) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 2 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `factory_method` | `Callable[[Any], Any]` | `MISSING` |  |

#### `CaseConf.create`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L351-L352`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L351-L352) (2 LOC)

```python
def create(self) -> Any
```

**Explanation:** Invokes `self.factory_method()` with no arguments to construct a fresh case object configured by this `CaseConf`.

**Returns:** `Any`

**Implementation Details:**
- Key calls: `self.factory_method`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 6)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/stored_object_backfill.py:201 (StoredObjectBackfill.backfill)`
- Test references: `test/krrood_test/conftest.py:191 (handles_and_containers_world)`, `test/krrood_test/conftest.py:197 (inferred_cabinets_world)`, `test/krrood_test/conftest.py:203 (doors_and_drawers_world)`, `test/krrood_test/test_eql/test_explanation.py:1050 (test_explanation_lifecycle_tied_to_instance._run)`, `test/krrood_test/test_ripple_down_rules/conftest.py:54 (handles_and_containers_world)` (+1 more)

### Class `RDRConclusion`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L356-L421`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L356-L421) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

This dataclass represents a conclusion of a Ripple Down Rule.
It contains the conclusion expression, the type of the conclusion, and the scope in which it is evaluated.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `_conclusion` | `Any` | *(required)* | The conclusion value. |
| `_frozen_case` | `Any` | *(required)* | The frozen case that the conclusion was made for. |
| `_rule` | `Rule` | *(required)* | The rule that gave this conclusion. |
| `_rdr` | `RippleDownRules` | *(required)* | The Ripple Down Rules that classified the case and produced this conclusion. |
| `_id` | `int` | `field(default_factory=lambda: uuid.uuid4().int)` | The unique identifier of the conclusion. |

#### `RDRConclusion.__getattribute__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L383-L393`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L383-L393) (11 LOC)

```python
def __getattribute__(self, name: str) -> Any
```

**Explanation:** Transparent attribute-interception hook on `RDRConclusion`: serves underscore-prefixed internal attributes directly from `object.__getattribute__`, and forwards all public attribute lookups to the wrapped `_conclusion` object while calling `self._record_dependency(attr_name=name)` to track whether the conclusion is accessed inside a rule expression.

**Parameters:**
- `name`: `str`

**Returns:** `Any`

**Implementation Details:**
- Key calls: `name.startswith`, `object.__getattribute__`, `getattr`, `self._record_dependency`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/patterns/role.py:168 (Role.__getattr__)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3583 (MujocoBuilder._find_entity)`, `semantic_digital_twin/src/semantic_digital_twin/adapters/multi_sim.py:3581 (MujocoBuilder._find_entity)`

#### `RDRConclusion.__setattr__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L395-L399`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L395-L399) (5 LOC)

```python
def __setattr__(self, name, value)
```

**Explanation:** Intercepts attribute assignments on `RDRConclusion`, routing underscore-prefixed internal fields to `object.__setattr__` and forwarding public attribute mutations to `self._wrapped`.

**Parameters:**
- `name`
- `value`

**Implementation Details:**
- Key calls: `name.startswith`, `object.__setattr__`, `setattr`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (13 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 13, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-core/src/krrood/patterns/caching.py:212 (MemoizationCache.attach)`, `krrood/krrood-core/src/krrood/patterns/role.py:221 (Role.__setattr__)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:108 (DomainObjectFinisher._finish_association_collections)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/domain_object_finishing.py:135 (DomainObjectFinisher._restore_container_types)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:148 (ObjectInheritingFromAlternativeMapping.copy_inherited_attributes)`, `krrood/krrood-ormatic/src/krrood/ormatic/data_access_objects/from_dao.py:274 (FromDataAccessObjectState.resolve_alternative_mapping)` (+7 more)
- Test references: `test/krrood_test/test_eql/test_verbalization/test_source_links.py:422 (test_ansi_formatter_wrap_link_osc8_enabled)`, `test/krrood_test/test_eql/test_verbalization/test_source_links.py:433 (test_ansi_formatter_wrap_link_osc8_disabled_returns_text)`

#### `RDRConclusion._record_dependency`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L401-L413`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L401-L413) (13 LOC)

```python
def _record_dependency(self, *, attr_name)
```

**Explanation:** Walks the current Python call stack via `inspect.stack()` looking for a frame executing `CallableExpression.__call__` (checking `func_name == '__call__'` and `type(local_self) is CallableExpression`). When detected, sets `self._used_in_tracker = True`, logs a diagnostic message, and stops searching.

**Parameters:**
- `attr_name`

**Implementation Details:**
- Mutates state: `self._used_in_tracker`
- Key calls: `inspect.stack`, `frame_info.frame.f_locals.get`, `type`, `print`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:391 (RDRConclusion.__getattribute__)`

#### `RDRConclusion.__hash__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L415-L416`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L415-L416) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Hashes an `RDRConclusion` wrapper by `hash(self.id)`.

**Implementation Details:**
- Key calls: `hash`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `RDRConclusion.__eq__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:L418-L421`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py#L418-L421) (4 LOC)

```python
def __eq__(self, other)
```

**Explanation:** Tests equality between two `RDRConclusion` instances by comparing `self.id == other.id`, returning `False` for any non-`RDRConclusion` object.

**Parameters:**
- `other`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
