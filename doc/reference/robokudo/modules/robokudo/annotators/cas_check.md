[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.cas_check`

- **Source:** [`robokudo/src/robokudo/annotators/cas_check.py`](../../../../../../robokudo/src/robokudo/annotators/cas_check.py) (144 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 1 top-level functions, 5 total functions/methods (5 active, 0 test-only, 0 unreferenced)

## Overview

Provides synchronous condition-checking annotators (`CASCheckFunc`, `CASCheckAnnotationTypeExists`, `CASCheckOHExists`) and helper `any_of_type_present` that inspect the `CAS` and immediately return `Status.SUCCESS` or `Status.FAILURE` without ever blocking in `RUNNING`. Used as behavior-tree guards before downstream annotators that require specific annotation types such as `ObjectHypothesis`.

> **Module docstring:** CAS condition checking utilities.

This module provides annotators for checking conditions in the Common Analysis System (CAS).
The annotators follow these principles:

* Return SUCCESS if condition is true
* Return FAILURE if condition is false
* Never return RUNNING status

> **Note:**
   For RUNNING status checks, use CASCondition from cas_condition.py instead.

## Contents

- **Top-Level Functions:** [`any_of_type_present`](#any_of_type_present)
- **Classes:** [`CASCheckFunc`](#class-cascheckfunc) (2 methods), [`CASCheckAnnotationTypeExists`](#class-cascheckannotationtypeexists) (1 methods), [`CASCheckOHExists`](#class-cascheckohexists) (1 methods)

## Top-Level Functions

### `any_of_type_present`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/cas_check.py:L77-L86`](../../../../../../robokudo/src/robokudo/annotators/cas_check.py#L77-L86) (10 LOC)

```python
def any_of_type_present(annotation_type: type, cas: CAS) -> bool
```

**Explanation:** Check if any annotations of a specific type exist in the CAS.

**Parameters:**
- `annotation_type`: `type` — Type of annotation to check for
- `cas`: `CAS` — Common Analysis System instance

**Returns:** `bool` — True if at least one annotation exists, False otherwise

**Implementation Details:**
- Key calls: `len`, `cas.filter_annotations_by_type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/cas_check.py:115 (CASCheckAnnotationTypeExists.__init__)`

## Classes

### Class `CASCheckFunc`

**Source:** [`robokudo/src/robokudo/annotators/cas_check.py:L26-L74`](../../../../../../robokudo/src/robokudo/annotators/cas_check.py#L26-L74) | **Bases:** `BaseAnnotator` | **Class references:** 1 prod, 0 test

Function-based CAS condition checker.

Evaluates a given function that checks conditions in the CAS and returns:

* SUCCESS if function returns True
* FAILURE if function returns False

> **Warning:**
   Will raise an exception if initialized without a function.

#### `CASCheckFunc.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/cas_check.py:L39-L58`](../../../../../../robokudo/src/robokudo/annotators/cas_check.py#L39-L58) (20 LOC)

```python
def __init__(self, name: str='CASCheckFunc', func: Callable[[CAS], bool] | None=None, raise_with_str: str='') -> None
```

**Explanation:** Initialize the CAS condition checker.

**Parameters:**
- `name`: `str` = `'CASCheckFunc'` — Name of this node in the behavior tree
- `func`: `Callable[[CAS], bool] | None` = `None` — Function that evaluates CAS conditions, must return bool
- `raise_with_str`: `str` = `''` — Error message to raise on failure, empty string disables raising

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.func`, `self.raise_with_str`
- Key calls: `CASCheckConfigurationError`, `super(CASCheckFunc, self).__init__`, `super`
- Raises: `CASCheckConfigurationError` (If func is None)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`
- Overridden by: `robokudo.annotators.cas_check.CASCheckAnnotationTypeExists.__init__`, `robokudo.annotators.cas_check.CASCheckOHExists.__init__`
- Intra-package callers: `robokudo/src/robokudo/annotators/cas_check.py:116 (CASCheckAnnotationTypeExists.__init__)`

#### `CASCheckFunc.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/cas_check.py:L60-L74`](../../../../../../robokudo/src/robokudo/annotators/cas_check.py#L60-L74) (15 LOC)

```python
def update(self) -> Status
```

**Explanation:** Check the CAS condition.

**Returns:** `Status` — SUCCESS if condition is True, FAILURE if False

**Implementation Details:**
- Key calls: `self.func`, `CASCheckFailed`, `self.get_cas`
- Raises: `CASCheckFailed` (If raise_with_str is set and condition is False)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

### Class `CASCheckAnnotationTypeExists`

**Source:** [`robokudo/src/robokudo/annotators/cas_check.py:L89-L118`](../../../../../../robokudo/src/robokudo/annotators/cas_check.py#L89-L118) | **Bases:** `CASCheckFunc` | **Class references:** 1 prod, 0 test

Check for existence of specific annotation types.

Specialized CASCheckFunc that:

* Checks for presence of specific annotation types
* Returns SUCCESS if at least one annotation exists
* Returns FAILURE if no annotations exist

#### `CASCheckAnnotationTypeExists.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/annotators/cas_check.py:L100-L118`](../../../../../../robokudo/src/robokudo/annotators/cas_check.py#L100-L118) (19 LOC)

```python
def __init__(self, name: str='CASCheckAnnotationTypeExists', annotation_type: type | None=None, raise_with_str: str='') -> None
```

**Explanation:** Initialize annotation type checker.

**Parameters:**
- `name`: `str` = `'CASCheckAnnotationTypeExists'` — Name of this node in the behavior tree
- `annotation_type`: `type | None` = `None` — Type of annotation to check for
- `raise_with_str`: `str` = `''` — Error message to raise on failure, empty string disables raising. This is useful in scenarios where you want to raise an error which will be sent via the Query Interface to the caller.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super(CASCheckAnnotationTypeExists, self).__init__`, `super`, `functools.partial`
- Raises: `CASCheckConfigurationError` (If func is None)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.cas_check.CASCheckFunc.__init__`, `robokudo.annotators.core.BaseAnnotator.__init__`
- Overridden by: `robokudo.annotators.cas_check.CASCheckOHExists.__init__`
- Intra-package callers: `robokudo/src/robokudo/annotators/cas_check.py:142 (CASCheckOHExists.__init__)`

### Class `CASCheckOHExists`

**Source:** [`robokudo/src/robokudo/annotators/cas_check.py:L121-L144`](../../../../../../robokudo/src/robokudo/annotators/cas_check.py#L121-L144) | **Bases:** `CASCheckAnnotationTypeExists` | **Class references:** 0 prod, 0 test

Check for existence of ObjectHypothesis annotations.

Specialized CASCheckAnnotationTypeExists that:

* Specifically checks for ObjectHypothesis annotations
* Returns SUCCESS if any ObjectHypothesis exists
* Returns FAILURE if no ObjectHypothesis exists

#### `CASCheckOHExists.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/cas_check.py:L132-L144`](../../../../../../robokudo/src/robokudo/annotators/cas_check.py#L132-L144) (13 LOC)

```python
def __init__(self, name: str='CASCheckOHExists', raise_with_str: str='') -> None
```

**Explanation:** Initialize ObjectHypothesis checker.

**Parameters:**
- `name`: `str` = `'CASCheckOHExists'` — Name of this node in the behavior tree
- `raise_with_str`: `str` = `''` — Error message to raise on failure, empty string disables raising

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super(CASCheckOHExists, self).__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.cas_check.CASCheckAnnotationTypeExists.__init__, robokudo.annotators.cas_check.CASCheckFunc.__init__, robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.cas_check.CASCheckAnnotationTypeExists.__init__`, `robokudo.annotators.cas_check.CASCheckFunc.__init__`, `robokudo.annotators.core.BaseAnnotator.__init__`
