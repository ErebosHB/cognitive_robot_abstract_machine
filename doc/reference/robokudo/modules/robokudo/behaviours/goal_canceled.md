[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.behaviours.goal_canceled`

- **Source:** [`robokudo/src/robokudo/behaviours/goal_canceled.py`](../../../../../../robokudo/src/robokudo/behaviours/goal_canceled.py) (67 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (2 active, 0 test-only, 1 unreferenced)

## Overview

Implements `GoalCanceled`, a `py_trees` guard behavior that inspects the blackboard for recorded exceptions and returns `Status.SUCCESS` when an error state requires canceling an active query goal or `Status.FAILURE` otherwise.

> **Module docstring:** Goal cancellation behavior for RoboKudo behavior trees.

This module provides a behavior that checks for goal cancellation by monitoring
error states on the behavior tree's blackboard. It is used to:

* Detect when goals should be canceled due to errors
* Provide clean termination of action sequences
* Support error handling in action servers

The behavior integrates with RoboKudo's error handling system to detect
conditions that should trigger goal cancellation.

## Contents

- **Classes:** [`GoalCanceled`](#class-goalcanceled) (3 methods)

## Classes

### Class `GoalCanceled`

**Source:** [`robokudo/src/robokudo/behaviours/goal_canceled.py:L24-L67`](../../../../../../robokudo/src/robokudo/behaviours/goal_canceled.py#L24-L67) | **Bases:** `Behaviour` | **Class references:** 0 prod, 0 test

A behavior that detects when goals should be canceled due to errors.

This behavior monitors the blackboard for error states and returns:
* SUCCESS if an error is detected, indicating the goal should be canceled
* FAILURE if no errors are present, indicating the goal can continue

It is typically used in action server implementations to handle error
conditions and provide clean goal cancellation.

#### `GoalCanceled.__init__`

- **Kind:** `dunder` | **Usage:** ⚫ Inactive Hook (Unreferenced Class) | **Source:** [`robokudo/src/robokudo/behaviours/goal_canceled.py:L36-L42`](../../../../../../robokudo/src/robokudo/behaviours/goal_canceled.py#L36-L42) (7 LOC)

```python
def __init__(self, name: str='GoalCanceled') -> None
```

**Explanation:** Initialize the GoalCanceled behavior.

**Parameters:**
- `name`: `str` = `'GoalCanceled'` — Name of the behavior node, defaults to "GoalCanceled"

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **⚫ Inactive Hook (Unreferenced Class)** — Protocol/framework hook on a class with no static production references (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `GoalCanceled.initialise`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/behaviours/goal_canceled.py:L44-L51`](../../../../../../robokudo/src/robokudo/behaviours/goal_canceled.py#L44-L51) (8 LOC)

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

#### `GoalCanceled.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/behaviours/goal_canceled.py:L53-L67`](../../../../../../robokudo/src/robokudo/behaviours/goal_canceled.py#L53-L67) (15 LOC)

```python
def update(self) -> Status
```

**Explanation:** Check if the current goal should be canceled.

This method:
* Checks for error states on the blackboard
* Returns SUCCESS if an error is found (goal should be canceled)
* Returns FAILURE if no errors are present (goal can continue)

**Returns:** `Status` — SUCCESS if goal should be canceled, FAILURE otherwise

**Implementation Details:**
- Key calls: `get_blackboard_exception`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `Behaviour.update`
