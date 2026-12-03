[Master Index](../../../../../../README.md) / [Package Guide (`krrood/krrood-rdr`)](../../../../README.md)

# Module `krrood.ripple_down_rules.datastructures.case`

- **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py) (450 lines)
- **Package / Subpackage:** `krrood/krrood-rdr`
- **Definitions:** 3 classes, 5 top-level functions, 22 total functions/methods (18 active, 0 test-only, 4 unreferenced)

## Overview

Defines the runtime `Case` container (a case-insensitive `UserDict` mirroring keys as attributes), `CaseAttribute` (multi-valued list wrapper with element-wise equality), `CaseAttributeValue`, and recursive conversion helpers (`create_case`, `create_or_update_case_from_attribute`, `create_case_attribute_from_iterable_attribute`, `create_cases_from_dataframe`). Also provides `show_current_and_corner_cases` to format side-by-side tabular comparisons between a new case and a rule's corner case for human and AI experts, and serves as a cross-package entry point imported by `semantic_digital_twin`'s generated `world_rdr` classifiers.

## Contents

- **Top-Level Functions:** [`create_cases_from_dataframe`](#create_cases_from_dataframe), [`create_case`](#create_case), [`create_or_update_case_from_attribute`](#create_or_update_case_from_attribute), [`create_case_attribute_from_iterable_attribute`](#create_case_attribute_from_iterable_attribute), [`show_current_and_corner_cases`](#show_current_and_corner_cases)
- **Classes:** [`Case`](#class-case) (9 methods), [`CaseAttributeValue`](#class-caseattributevalue) (2 methods), [`CaseAttribute`](#class-caseattribute) (6 methods)

## Top-Level Functions

### `create_cases_from_dataframe`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L213-L226`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L213-L226) (14 LOC)

```python
def create_cases_from_dataframe(df: DataFrame, name: str | None=None) -> list[Case]
```

**Explanation:** Create cases from a pandas DataFrame.

**Parameters:**
- `df`: `DataFrame` — The DataFrame to create cases from.
- `name`: `str | None` = `None` — The semantic name of the DataFrame that describes the DataFrame.

**Returns:** `list[Case]` — The cases of the DataFrame.

**Implementation Details:**
- Key calls: `df.iterrows`, `case[col_name].item`, `cases.append`, `Case`, `list`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:249 (create_case)`
- Test references: `test/krrood_test/test_ripple_down_rules/datasets.py:149 (load_zoo_dataset)`

### `create_case`

- **Kind:** `function` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L229-L298`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L229-L298) (70 LOC)

```python
def create_case(obj: Any, recursion_idx: int=0, max_recursion_idx: int=0, obj_name: str | None=None, parent_is_iterable: bool=False) -> Case
```

**Explanation:** Converts an arbitrary Python object, `DataFrame`, dict, or ORM row into a `Case` suitable for RDR evaluation up to `max_recursion_idx`. Dispatches `DataFrame`s to `create_cases_from_dataframe`, returns existing `Case` or non-`SQLTable` dataclasses directly, wraps primitives/depth-limited objects/SQLAlchemy metadata in a leaf `Case`, and otherwise recursively populates dictionary entries and public non-callable attributes via `create_or_update_case_from_attribute`. Actively used cross-package by `semantic_digital_twin`'s generated `world_rdr` classifiers.

**Contract (Docstring):** Create a case from an object.

**Parameters:**
- `obj`: `Any` — The object to create a case from.
- `recursion_idx`: `int` = `0` — The current recursion index.
- `max_recursion_idx`: `int` = `0` — The maximum recursion index to prevent infinite recursion.
- `obj_name`: `str | None` = `None` — The name of the object.
- `parent_is_iterable`: `bool` = `False` — Boolean indicating whether the parent object is iterable or not.

**Returns:** `Case` — The case that represents the object.

**Implementation Details:**
- Key calls: `dir`, `attr.startswith`, `callable`, `getattr`, `create_or_update_case_from_attribute`, `isinstance`, `obj.items`, `Case`, `type`, `id` (+3 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (2 sites) (cross-pkg: 2, intra-pkg: 8, dynamic: 0, tests: 4)
- Cross-package callers: `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_rdr.py:18 (classify)`, `semantic_digital_twin/src/semantic_digital_twin/reasoning/world_rdr/world_semantic_annotations_mcrdr.py:56 (classify)`
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/callable_expression.py:186 (CallableExpression.__call__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:73 (Case.from_obj)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:379 (create_case_attribute_from_iterable_attribute)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/dataclasses.py:176 (CaseQuery.case)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:636 (Oracle._attribute_dict)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/helpers.py:50 (general_rdr_classify)` (+2 more)
- Test references: `test/krrood_test/test_ripple_down_rules/test_results/datasets_physical_object_is_a_robot/physical_object_is_a_robot_output__scrdr.py:16 (classify)`, `test/krrood_test/test_ripple_down_rules/test_results/datasets_physical_object_is_a_robot/physical_object_is_a_robot_rdr.py:15 (classify)`, `test/krrood_test/test_ripple_down_rules/test_results/datasets_physical_object_select_objects_that_are_parts_of_robot/physical_object_select_objects_that_are_parts_of_robot_output__mcrdr.py:17 (classify)`, `test/krrood_test/test_ripple_down_rules/test_results/datasets_physical_object_select_objects_that_are_parts_of_robot/physical_object_select_objects_that_are_parts_of_robot_rdr.py:17 (classify)`

### `create_or_update_case_from_attribute`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L301-L341`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L301-L341) (41 LOC)

```python
def create_or_update_case_from_attribute(attr_value: Any, name: str, obj: Any, obj_name: str | None=None, recursion_idx: int=0, max_recursion_idx: int=1, parent_is_iterable: bool=False, case: Case | None=None) -> Case
```

**Explanation:** Populates a single attribute `name` with value `attr_value` on `case` (allocating a new `Case` if `None`). Flattens nested `dict`/`UserDict` values under `'{obj_name}.{k}'`, converts non-string iterables into structured `CaseAttribute` wrappers via `create_case_attribute_from_iterable_attribute` with incremented `recursion_idx`, and assigns scalar values directly (wrapped in `make_list` when `parent_is_iterable` is true).

**Contract (Docstring):** Create or update a case from an attribute of the object that the case represents.

**Parameters:**
- `attr_value`: `Any` — The attribute value.
- `name`: `str` — The name of the attribute.
- `obj`: `Any` — The parent object of the attribute.
- `obj_name`: `str | None` = `None` — The parent object name.
- `recursion_idx`: `int` = `0` — The recursion index to prevent infinite recursion.
- `max_recursion_idx`: `int` = `1` — The maximum recursion index.
- `parent_is_iterable`: `bool` = `False` — Boolean indicating whether the parent object is iterable or not.
- `case`: `Case | None` = `None` — The case to update.

**Returns:** `Case` — The updated/created case.

**Implementation Details:**
- Key calls: `hasattr`, `isinstance`, `create_case_attribute_from_iterable_attribute`, `make_list`, `case.update`, `attr_value.items`, `Case`, `type`, `id`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:274 (create_case)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:288 (create_case)`

### `create_case_attribute_from_iterable_attribute`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L344-L392`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L344-L392) (49 LOC)

```python
def create_case_attribute_from_iterable_attribute(attr_value: Any, name: str, obj: Any, obj_name: str | None=None, recursion_idx: int=0, max_recursion_idx: int=1) -> CaseAttribute
```

**Explanation:** Builds a `CaseAttribute` from an iterable attribute (or dict values) so expert rules can inspect both the sequence and aggregated sub-attributes of its elements. Infers element type from the first item or `get_value_type_from_type_hint`, recursively converts every element with `create_case(..., parent_is_iterable=True)` into an aggregating `attr_case`, and attaches each aggregated sub-attribute onto the returned `CaseAttribute` instance via `setattr`.

**Contract (Docstring):** Get a case attribute from an iterable attribute.

**Parameters:**
- `attr_value`: `Any` — The iterable attribute to get the case from.
- `name`: `str` — The name of the case.
- `obj`: `Any` — The parent object of the iterable.
- `obj_name`: `str | None` = `None` — The parent object name.
- `recursion_idx`: `int` = `0` — The recursion index to prevent infinite recursion.
- `max_recursion_idx`: `int` = `1` — The maximum recursion index.

**Returns:** `CaseAttribute` — A case attribute that represents the original iterable attribute.

**Implementation Details:**
- Key calls: `attr_case.items`, `setattr`, `enumerate`, `create_case`, `attr_case.update`, `CaseAttribute`, `Case`, `id`, `len`, `type` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:330 (create_or_update_case_from_attribute)`

### `show_current_and_corner_cases`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L395-L450`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L395-L450) (56 LOC)

```python
def show_current_and_corner_cases(case: Any, targets: dict[str, Any] | None=None, current_conclusions: dict[str, Any] | None=None, last_evaluated_rule: Rule | None=None) -> str
```

**Explanation:** Builds a formatted multi-row ASCII table comparing the current `case` (plus optional `targets` and `current_conclusions`) against `last_evaluated_rule.corner_case` when refining or adding an alternative to a rule. Normalizes SQLAlchemy `SQLTable` rows (`row_to_dict`), dataclasses (`dataclass_to_dict`), and generic `Case` objects (`copy_case`), appends the corner case's evaluated conclusion when `last_evaluated_rule.fired`, and renders the rows with `table_rows_as_str` for human and AI expert prompts.

**Contract (Docstring):** Get the the data to show of the new case and if last evaluated rule exists also show
that of the corner case.

**Parameters:**
- `case`: `Any` — The new case.
- `targets`: `dict[str, Any] | None` = `None` — The target attribute of the case.
- `current_conclusions`: `dict[str, Any] | None` = `None` — The current conclusions of the case.
- `last_evaluated_rule`: `Rule | None` = `None` — The last evaluated rule in the RDR.

**Returns:** `str`

**Implementation Details:**
- Key calls: `table_rows_as_str`, `last_evaluated_rule.conclusion`, `corner_row_dict.update`, `all_table_rows.append`, `case_dict.update`, `isinstance`, `row_to_dict`, `is_dataclass`, `dataclass_to_dict`, `copy_case` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:397 (Human.ask_for_conditions)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/experts.py:516 (Human.ask_for_conclusion)`

## Classes

### Class `Case`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L29-L136`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L29-L136) | **Bases:** `UserDict` | **Class references:** 50 prod, 23 test

A collection of attributes that represents a set of attributes of a case.

This is a dictionary where the keys are the names of the attributes and the values
are the attributes. All are stored in lower case, and can be accessed using the dot
notation as well as the dictionary access notation.

#### `Case.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L38-L58`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L38-L58) (21 LOC)

```python
def __init__(self, _obj_type: type, _id: Hashable | None=None, _name: str | None=None, original_object: Any | None=None, **kwargs)
```

**Explanation:** Create a new case.

**Parameters:**
- `_obj_type`: `type` — The original type of the object that the case represents.
- `_id`: `Hashable | None` = `None` — The id of the case.
- `_name`: `str | None` = `None` — The semantic name that describes the case.
- `original_object`: `Any | None` = `None`
- `**kwargs` — The attributes of the case.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self._id`, `self._name`, `self._obj_type`, `self._original_object`
- Key calls: `id`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Case.from_obj`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L61-L73`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L61-L73) (13 LOC)

```python
@classmethod
def from_obj(cls, *, obj: Any, obj_name: str | None=None, max_recursion_idx: int=3) -> Case
```

**Explanation:** Create a case from an object.

**Parameters:**
- `obj`: `Any` — The object to create a case from.
- `obj_name`: `str | None` = `None` — The name of the object.
- `max_recursion_idx`: `int` = `3` — The maximum recursion index to prevent infinite recursion.

**Returns:** `Case` — The case that represents the object.

**Implementation Details:**
- Key calls: `create_case`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Case.__getitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L75-L76`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L75-L76) (2 LOC)

```python
def __getitem__(self, item: str) -> Any
```

**Explanation:** Overrides `UserDict.__getitem__` to normalize string attribute keys with `item.lower()`, enabling case-insensitive dictionary access to case attributes.

**Parameters:**
- `item`: `str`

**Returns:** `Any`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__getitem__`, `super`, `item.lower`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Case.__setitem__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L78-L91`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L78-L91) (14 LOC)

```python
def __setitem__(self, name: str, value: Any)
```

**Explanation:** Overrides `UserDict.__setitem__` with case-insensitive key normalization, automatic list merging, and attribute mirroring. Lowercases `name`, merges values into an existing or incoming `list` via `make_list` when `name` is already present, updates the underlying `UserDict`, and calls `setattr(self, name, self[name])` so expert expressions can read `case.<attr>` directly.

**Parameters:**
- `name`: `str`
- `value`: `Any`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `setattr`, `isinstance`, `self[name].extend`, `make_list`, `new_list.extend`, `super().__setitem__`, `super`, `name.lower`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Case.__contains__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L93-L96`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L93-L96) (4 LOC)

```python
def __contains__(self, item)
```

**Explanation:** Implements membership testing `item in case` with support for `type` and `Enum` keys (extracting `item.__name__`) and case-insensitive lookup via `super().__contains__(item.lower())`.

**Parameters:**
- `item`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__contains__`, `super`, `item.lower`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Case.__delitem__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L98-L99`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L98-L99) (2 LOC)

```python
def __delitem__(self, key)
```

**Explanation:** Deletes a key from the `Case` dictionary after normalizing `key.lower()` to stay consistent with `__getitem__` and `__setitem__`.

**Parameters:**
- `key`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__delitem__`, `super`, `key.lower`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/type_dict.py:67 (TypeDict.__delitem__)`

#### `Case.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L101-L102`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L101-L102) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Hashes a `Case` using its stored integer `self._id` (typically `id(original_object)`), enabling cases to be stored in sets or dictionaries even though `UserDict` is mutable.

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Case.__deepcopy__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L104-L120`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L104-L120) (17 LOC)

```python
def __deepcopy__(self, memo: dict[Hashable, Any]) -> Case
```

**Explanation:** Create a deep copy of the case.

**Parameters:**
- `memo`: `dict[Hashable, Any]` — A dictionary to keep track of objects that have already been copied.

**Returns:** `Case` — A deep copy of the case.

**Implementation Details:**
- Key calls: `self.items`, `deepcopy`, `Case`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `Case.__copy__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L122-L136`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L122-L136) (15 LOC)

```python
def __copy__(self) -> Case
```

**Explanation:** Create a shallow copy of the case.

**Returns:** `Case` — A shallow copy of the case.

**Implementation Details:**
- Key calls: `self.items`, `copy`, `Case`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-random-events/src/krrood/random_events/polytope.py:154 (Polytope.copy)`

### Class `CaseAttributeValue`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L140-L161`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L140-L161) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 0 prod, 0 test

Encapsulates a single value of a case attribute, it adds an id to the value.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `id` | `Hashable` | *(required)* | The row id of the column value. |
| `value` | `Any` | *(required)* | The value of the column. |

#### `CaseAttributeValue.__eq__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L155-L158`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L155-L158) (4 LOC)

```python
def __eq__(self, other)
```

**Explanation:** Compares two `CaseAttributeValue` instances for equality by returning `False` for non-`CaseAttributeValue` objects and otherwise comparing `self.value == other.value`.

**Parameters:**
- `other`

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:201 (CaseAttribute.__eq__)`, `krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:202 (CaseAttribute.__eq__)`

#### `CaseAttributeValue.__hash__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L160-L161`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L160-L161) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Returns `self.id` as the hash value of a `CaseAttributeValue` instance.

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

### Class `CaseAttribute`

**Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L164-L210`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L164-L210) | **Bases:** `list` | **Class references:** 7 prod, 4 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `nullable` | `bool` | `True` | A boolean indicating whether the case attribute can be None or not. |
| `mutually_exclusive` | `bool` | `False` | A boolean indicating whether the case attribute is mutually exclusive or not.  (i.e. can only have one value) |

#### `CaseAttribute.from_obj`

- **Kind:** `classmethod` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L178-L179`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L178-L179) (2 LOC)

```python
@classmethod
def from_obj(cls, *, values: list[Any]) -> CaseAttribute
```

**Explanation:** Convenience factory classmethod that wraps a scalar or iterable `values` into a `CaseAttribute` list via `cls(make_list(values))`. Currently unreferenced in production code.

**Parameters:**
- `values`: `list[Any]`

**Returns:** `CaseAttribute`

**Implementation Details:**
- Key calls: `cls`, `make_list`

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CaseAttribute.as_dict`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L182-L188`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L182-L188) (7 LOC)

```python
@property
def as_dict(self) -> dict[str, Any]
```

**Explanation:** Get the case attribute as a dictionary.

**Returns:** `dict[str, Any]` — The case attribute as a dictionary.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CaseAttribute.filter_by`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L190-L197`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L190-L197) (8 LOC)

```python
def filter_by(self, *, condition: CallableExpression) -> CaseAttribute
```

**Explanation:** Filter the column by a condition.

**Parameters:**
- `condition`: `CallableExpression` — The condition to filter by.

**Returns:** `CaseAttribute` — The filtered column.

**Implementation Details:**
- Key calls: `self.__class__`, `condition`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-ormatic/src/krrood/ormatic/eql_interface.py:574 (DomainValueExtractor._resolve_dao_instance)`

#### `CaseAttribute.__eq__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L199-L202`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L199-L202) (4 LOC)

```python
def __eq__(self, other)
```

**Explanation:** Overrides `list.__eq__` so a `CaseAttribute` can be compared directly against either a list or a scalar value: wraps non-list `other` objects with `make_list(other)` before delegating to `super().__eq__`.

**Parameters:**
- `other`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__eq__`, `super`, `isinstance`, `make_list`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CaseAttribute.__hash__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L204-L205`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L204-L205) (2 LOC)

```python
def __hash__(self)
```

**Explanation:** Provides identity-based hashing via `hash(id(self))` so mutable `CaseAttribute` list instances can participate in sets and dictionary keys.

**Implementation Details:**
- Key calls: `hash`, `id`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `CaseAttribute.__str__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py:L207-L210`](../../../../../../../../krrood/krrood-rdr/src/krrood/ripple_down_rules/datastructures/case.py#L207-L210) (4 LOC)

```python
def __str__(self)
```

**Explanation:** Formats a `CaseAttribute` for display: returns `'None'` when empty, unwraps single-element attributes to `str(next(iter(self)))`, and prints a Python list string when multiple values are held.

**Implementation Details:**
- Key calls: `len`, `str`, `next`, `iter`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
