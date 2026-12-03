[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.filter`

- **Source:** [`robokudo/src/robokudo/annotators/filter.py`](../../../../../../robokudo/src/robokudo/annotators/filter.py) (96 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 3 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements `FilterAnnotator`, a configurable behavior-tree annotator that evaluates a user-supplied filter callable (`func`) with optional positional and keyword arguments against pipeline annotations or CAS data.

> **Module docstring:** Filter annotator for RoboKudo.

This module provides an annotator for filtering annotations based on custom conditions.
It supports:

* Dynamic filtering through callable functions
* Custom filter arguments
* In-place annotation list modification
* Flexible condition evaluation

The module is used for:

* Annotation filtering
* Data preprocessing
* Result refinement
* Conditional processing

## Contents

- **Classes:** [`FilterAnnotator`](#class-filterannotator) (2 methods), [`FilterAnnotator.Descriptor`](#class-filterannotatordescriptor) (0 methods), [`FilterAnnotator.Descriptor.Parameters`](#class-filterannotatordescriptorparameters) (1 methods)

## Classes

### Class `FilterAnnotator`

**Source:** [`robokudo/src/robokudo/annotators/filter.py:L28-L96`](../../../../../../robokudo/src/robokudo/annotators/filter.py#L28-L96) | **Bases:** `BaseAnnotator` | **Class references:** 0 prod, 3 test

Annotator for applying filter conditions to annotations.

This annotator applies a provided filter function to the current set of
annotations, modifying the annotation list in-place based on the filter results.

#### `FilterAnnotator.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/filter.py:L60-L71`](../../../../../../robokudo/src/robokudo/annotators/filter.py#L60-L71) (12 LOC)

```python
def __init__(self, name: str='FilterAnnotator', descriptor: FilterAnnotator.Descriptor | None=None) -> None
```

**Explanation:** Initialize the filter annotator.

**Parameters:**
- `name`: `str` = `'FilterAnnotator'` — Annotator name
- `descriptor`: `FilterAnnotator.Descriptor | None` = `None` — Configuration descriptor

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `self.logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `FilterAnnotator.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/filter.py:L73-L96`](../../../../../../robokudo/src/robokudo/annotators/filter.py#L73-L96) (24 LOC)

```python
def update(self) -> Status
```

**Explanation:** Apply the filter function to current annotations.

The filter function is applied to each annotation with the configured
arguments. Only annotations that pass the filter are kept.

**Returns:** `Status` — SUCCESS status

**Implementation Details:**
- Key calls: `self.get_cas`, `func`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`

### Class `FilterAnnotator.Descriptor`

**Source:** [`robokudo/src/robokudo/annotators/filter.py:L36-L58`](../../../../../../robokudo/src/robokudo/annotators/filter.py#L36-L58) | **Bases:** `BaseAnnotator.Descriptor` | **Class references:** 0 prod, 0 test

Configuration descriptor for filter annotator.

:ivar parameters: Filter parameters

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `FilterAnnotator.Descriptor.Parameters`

**Source:** [`robokudo/src/robokudo/annotators/filter.py:L44-L55`](../../../../../../robokudo/src/robokudo/annotators/filter.py#L44-L55) | **Class references:** 1 prod, 0 test

Parameter container for filter configuration.

#### `FilterAnnotator.Descriptor.Parameters.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/annotators/filter.py:L47-L55`](../../../../../../robokudo/src/robokudo/annotators/filter.py#L47-L55) (9 LOC)

```python
def __init__(self) -> None
```

**Explanation:** Initializes parameters for `FilterAnnotator`, setting `func`, `func_args`, and `func_kwargs` to `None`. Callers override these fields on the descriptor to supply a custom predicate or filtering callable and its arguments.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.func`, `self.func_args`, `self.func_kwargs`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
