[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.behaviours.clear_errors`

- **Source:** [`robokudo/src/robokudo/behaviours/clear_errors.py`](../../../../../../robokudo/src/robokudo/behaviours/clear_errors.py) (64 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ClearErrors`, a `py_trees` housekeeping behavior that invokes `clear_blackboard_exception()` to reset any stored blackboard error before starting a fresh perception cycle (included in `pipeline_init`).

> **Module docstring:** Error handling behavior for RoboKudo behavior trees.

This module provides a behavior that clears error states stored on the behavior
tree's blackboard. It is typically used:

* At the start of a pipeline to ensure a clean error state
* After error recovery to reset error flags
* Before starting new processing sequences

The behavior integrates with RoboKudo's error handling system to manage
error states across the behavior tree.

## Contents

- **Classes:** [`ClearErrors`](#class-clearerrors) (3 methods)

## Classes

### Class `ClearErrors`

**Source:** [`robokudo/src/robokudo/behaviours/clear_errors.py:L21-L64`](../../../../../../robokudo/src/robokudo/behaviours/clear_errors.py#L21-L64) | **Bases:** `Behaviour` | **Class references:** 3 prod, 0 test

A behavior that clears error states from the blackboard.

This behavior is used to reset error conditions that may have been
recorded on the behavior tree's blackboard. It is commonly used:

* As part of pipeline initialization
* After error recovery sequences
* Before starting new processing tasks

The behavior always returns SUCCESS after clearing errors.

#### `ClearErrors.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/behaviours/clear_errors.py:L35-L41`](../../../../../../robokudo/src/robokudo/behaviours/clear_errors.py#L35-L41) (7 LOC)

```python
def __init__(self, name: str='ClearErrors') -> None
```

**Explanation:** Initialize the ClearErrors behavior.

**Parameters:**
- `name`: `str` = `'ClearErrors'` — Name of the behavior node, defaults to "ClearErrors"

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ClearErrors.initialise`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/behaviours/clear_errors.py:L43-L50`](../../../../../../robokudo/src/robokudo/behaviours/clear_errors.py#L43-L50) (8 LOC)

```python
def initialise(self) -> None
```

**Explanation:** Initialize the behavior.

This method is called when the behavior is first ticked. No initialization is
needed for this behavior.

**Returns:** `None`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.initialise) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `Behaviour.initialise`

#### `ClearErrors.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/behaviours/clear_errors.py:L52-L64`](../../../../../../robokudo/src/robokudo/behaviours/clear_errors.py#L52-L64) (13 LOC)

```python
def update(self) -> Status
```

**Explanation:** Clear any error states from the blackboard.

This method:
* Calls the error handling utility to clear blackboard exceptions
* Always returns SUCCESS since clearing errors cannot fail

**Returns:** `Status` — Always returns SUCCESS

**Implementation Details:**
- Key calls: `clear_blackboard_exception`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `Behaviour.update`
