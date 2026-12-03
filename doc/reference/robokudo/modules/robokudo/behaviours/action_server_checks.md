[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.behaviours.action_server_checks`

- **Source:** [`robokudo/src/robokudo/behaviours/action_server_checks.py`](../../../../../../robokudo/src/robokudo/behaviours/action_server_checks.py) (289 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 6 classes, 0 top-level functions, 12 total functions/methods (12 active, 0 test-only, 0 unreferenced)

## Overview

Provides `py_trees` guard behaviors for coordinating RoboKudo pipeline ticks with the ROS 2 `QueryActionServer`, including `ActionServerPresentAndDone` which pauses tree progression while the action server is delivering blackboard exceptions or still finalizing an active goal.

> **Module docstring:** Action server monitoring behaviors for RoboKudo behavior trees.

This module provides behaviors for monitoring and controlling ROS action servers
in RoboKudo. It includes behaviors for:

* Checking action server activity state
* Handling preemption requests
* Managing goal abortion
* Exception handling

These behaviors are typically used in pipelines that interact with ROS action
servers to ensure proper state management and error handling.

## Contents

- **Classes:** [`ActionServerActive`](#class-actionserveractive) (2 methods), [`ActionServerCheck`](#class-actionservercheck) (2 methods), [`ActionServerNoPreemptRequest`](#class-actionservernopreemptrequest) (2 methods), [`AbortGoal`](#class-abortgoal) (2 methods), [`RunningUntilExceptionHandled`](#class-runninguntilexceptionhandled) (2 methods), [`ActionServerPresentAndDone`](#class-actionserverpresentanddone) (2 methods)

## Classes

### Class `ActionServerActive`

**Source:** [`robokudo/src/robokudo/behaviours/action_server_checks.py:L32-L68`](../../../../../../robokudo/src/robokudo/behaviours/action_server_checks.py#L32-L68) | **Bases:** `Behaviour` | **Class references:** 0 prod, 0 test

A behavior that checks if an action server is active.

This behavior monitors the action server's state and returns:
* SUCCESS if the server is active and processing a goal
* FAILURE if the server is not found or not active

#### `ActionServerActive.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/behaviours/action_server_checks.py:L41-L47`](../../../../../../robokudo/src/robokudo/behaviours/action_server_checks.py#L41-L47) (7 LOC)

```python
def __init__(self, name: str='ActionServerActive') -> None
```

**Explanation:** Initialize the ActionServerActive behavior.

**Parameters:**
- `name`: `str` = `'ActionServerActive'` — Name of the behavior node, defaults to "ActionServerActive"

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/behaviours/action_server_checks.py:91 (ActionServerCheck.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:135 (ActionServerNoPreemptRequest.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:175 (AbortGoal.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:218 (RunningUntilExceptionHandled.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:261 (ActionServerPresentAndDone.__init__)`

#### `ActionServerActive.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/behaviours/action_server_checks.py:L49-L68`](../../../../../../robokudo/src/robokudo/behaviours/action_server_checks.py#L49-L68) (20 LOC)

```python
def update(self) -> Status
```

**Explanation:** Check if the action server is active.

This method:
* Retrieves the action server from the blackboard
* Checks if it exists and is active
* Returns appropriate status based on server state

**Returns:** `Status` — SUCCESS if server is active, FAILURE otherwise

**Implementation Details:**
- Key calls: `action_server.is_active`, `blackboard.get`, `Blackboard`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `Behaviour.update`

### Class `ActionServerCheck`

**Source:** [`robokudo/src/robokudo/behaviours/action_server_checks.py:L71-L113`](../../../../../../robokudo/src/robokudo/behaviours/action_server_checks.py#L71-L113) | **Bases:** `Behaviour` | **Class references:** 6 prod, 0 test

A behavior that monitors action server state transitions.

This behavior is used to ensure proper pipeline synchronization with
action server state. It returns:
* RUNNING if the server is active (processing a goal)
* FAILURE if the server is not found
* SUCCESS if the server is no longer active

This prevents pipelines from proceeding until action server processing
is complete.

#### `ActionServerCheck.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/behaviours/action_server_checks.py:L85-L91`](../../../../../../robokudo/src/robokudo/behaviours/action_server_checks.py#L85-L91) (7 LOC)

```python
def __init__(self, name: str='ActionServerCheck') -> None
```

**Explanation:** Initialize the ActionServerCheck behavior.

**Parameters:**
- `name`: `str` = `'ActionServerCheck'` — Name of the behavior node, defaults to "ActionServerCheck"

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/behaviours/action_server_checks.py:47 (ActionServerActive.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:135 (ActionServerNoPreemptRequest.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:175 (AbortGoal.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:218 (RunningUntilExceptionHandled.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:261 (ActionServerPresentAndDone.__init__)`

#### `ActionServerCheck.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/behaviours/action_server_checks.py:L93-L113`](../../../../../../robokudo/src/robokudo/behaviours/action_server_checks.py#L93-L113) (21 LOC)

```python
def update(self) -> Status
```

**Explanation:** Check action server state.

This method:
* Retrieves the action server from the blackboard
* Returns RUNNING if server is active
* Returns FAILURE if server not found
* Returns SUCCESS if server is no longer active

**Returns:** `Status` — Status based on server state

**Implementation Details:**
- Key calls: `action_server.is_active`, `blackboard.get`, `Blackboard`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `Behaviour.update`

### Class `ActionServerNoPreemptRequest`

**Source:** [`robokudo/src/robokudo/behaviours/action_server_checks.py:L116-L154`](../../../../../../robokudo/src/robokudo/behaviours/action_server_checks.py#L116-L154) | **Bases:** `Behaviour` | **Class references:** 6 prod, 0 test

A behavior that handles action server preemption requests.

This behavior monitors for preemption requests and handles them by:
* Checking if a preempt request exists on the blackboard
* Acknowledging the request if found
* Returning appropriate status to trigger preemption

:ivar name: Name of the behavior node

#### `ActionServerNoPreemptRequest.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/behaviours/action_server_checks.py:L128-L135`](../../../../../../robokudo/src/robokudo/behaviours/action_server_checks.py#L128-L135) (8 LOC)

```python
def __init__(self, name: str='ActionServerNoPreemptRequest') -> None
```

**Explanation:** Initialize the ActionServerNoPreemptRequest behavior.

**Parameters:**
- `name`: `str` = `'ActionServerNoPreemptRequest'` — Name of the behavior node, defaults to "ActionServerNoPreemptRequest"

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/behaviours/action_server_checks.py:47 (ActionServerActive.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:91 (ActionServerCheck.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:175 (AbortGoal.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:218 (RunningUntilExceptionHandled.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:261 (ActionServerPresentAndDone.__init__)`

#### `ActionServerNoPreemptRequest.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/behaviours/action_server_checks.py:L137-L154`](../../../../../../robokudo/src/robokudo/behaviours/action_server_checks.py#L137-L154) (18 LOC)

```python
def update(self) -> Status
```

**Explanation:** Check for and handle preemption requests.

This method:
* Checks the blackboard for preemption requests
* Acknowledges requests if found
* Returns FAILURE to trigger preemption on request
* Returns SUCCESS if no preemption requested

**Returns:** `Status` — FAILURE if preemption requested, SUCCESS otherwise

**Implementation Details:**
- Key calls: `blackboard.get`, `blackboard.set`, `Blackboard`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `Behaviour.update`

### Class `AbortGoal`

**Source:** [`robokudo/src/robokudo/behaviours/action_server_checks.py:L157-L193`](../../../../../../robokudo/src/robokudo/behaviours/action_server_checks.py#L157-L193) | **Bases:** `Behaviour` | **Class references:** 2 prod, 0 test

A behavior that aborts the current goal with an error message.

This behavior raises an exception that is caught and stored on the blackboard to
trigger goal abortion. It is used to explicitly terminate goals with a specified
error message.

#### `AbortGoal.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/behaviours/action_server_checks.py:L166-L180`](../../../../../../robokudo/src/robokudo/behaviours/action_server_checks.py#L166-L180) (15 LOC)

```python
def __init__(self, name: str='AbortGoal', msg: str='Goal has been aborted') -> None
```

**Explanation:** Initialize the AbortGoal behavior.

**Parameters:**
- `name`: `str` = `'AbortGoal'` — Name of the behavior node, defaults to "AbortGoal"
- `msg`: `str` = `'Goal has been aborted'` — Error message for goal abortion, defaults to "Goal has been aborted"

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.msg`
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/behaviours/action_server_checks.py:47 (ActionServerActive.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:91 (ActionServerCheck.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:135 (ActionServerNoPreemptRequest.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:218 (RunningUntilExceptionHandled.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:261 (ActionServerPresentAndDone.__init__)`

#### `AbortGoal.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/behaviours/action_server_checks.py:L183-L193`](../../../../../../robokudo/src/robokudo/behaviours/action_server_checks.py#L183-L193) (11 LOC)

```python
@catch_and_raise_to_blackboard
def update(self) -> Status
```

**Explanation:** Abort the current goal.

This method raises an exception with the specified message. The exception is
caught by the decorator and stored on the blackboard.

**Returns:** `Status` — Never returns due to exception

**Implementation Details:**
- Key calls: `Exception`
- Raises: `Exception` (Always raises an exception with the abort message)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `Behaviour.update`

### Class `RunningUntilExceptionHandled`

**Source:** [`robokudo/src/robokudo/behaviours/action_server_checks.py:L196-L245`](../../../../../../robokudo/src/robokudo/behaviours/action_server_checks.py#L196-L245) | **Bases:** `Behaviour` | **Class references:** 0 prod, 0 test

A behavior that waits for exception handling to complete.

This behavior monitors the blackboard for active exceptions and returns RUNNING
until they are cleared. It is used to prevent further processing until error
conditions are resolved.

#### `RunningUntilExceptionHandled.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/behaviours/action_server_checks.py:L205-L223`](../../../../../../robokudo/src/robokudo/behaviours/action_server_checks.py#L205-L223) (19 LOC)

```python
def __init__(self, name: str='RunningUntilExceptionHandled', msg: str='Running Until Exception Handled') -> None
```

**Explanation:** Initialize the RunningUntilExceptionHandled behavior.

**Parameters:**
- `name`: `str` = `'RunningUntilExceptionHandled'` — Name of the behavior node, defaults to "RunningUntilExceptionHandled"
- `msg`: `str` = `'Running Until Exception Handled'` — Status message for waiting state, defaults to "Running Until Exception Handled"

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.msg`
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/behaviours/action_server_checks.py:47 (ActionServerActive.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:91 (ActionServerCheck.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:135 (ActionServerNoPreemptRequest.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:175 (AbortGoal.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:261 (ActionServerPresentAndDone.__init__)`

#### `RunningUntilExceptionHandled.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/behaviours/action_server_checks.py:L225-L245`](../../../../../../robokudo/src/robokudo/behaviours/action_server_checks.py#L225-L245) (21 LOC)

```python
def update(self) -> Status
```

**Explanation:** Check if exception handling is complete.

This method:
* Checks for active exceptions on the blackboard
* Returns SUCCESS if no exceptions are present
* Returns RUNNING if exceptions still need handling

**Returns:** `Status` — SUCCESS if no exceptions, RUNNING otherwise

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `get_blackboard_exception`, `has_blackboard_exception`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `Behaviour.update`

### Class `ActionServerPresentAndDone`

**Source:** [`robokudo/src/robokudo/behaviours/action_server_checks.py:L248-L289`](../../../../../../robokudo/src/robokudo/behaviours/action_server_checks.py#L248-L289) | **Bases:** `Behaviour` | **Class references:** 2 prod, 0 test

A behaviour that checks whether an action server is present and represents its
state.

#### `ActionServerPresentAndDone.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/behaviours/action_server_checks.py:L254-L261`](../../../../../../robokudo/src/robokudo/behaviours/action_server_checks.py#L254-L261) (8 LOC)

```python
def __init__(self, name: str='ActionServerPresentAndDone') -> None
```

**Explanation:** Initialize the ActionServerPresentAndDone behaviour.

**Parameters:**
- `name`: `str` = `'ActionServerPresentAndDone'` — Name of the behaviour node, defaults to "ActionServerPresentAndDone"

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (5 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 5, tests: 0)
- Polymorphic/dynamic production references: `robokudo/src/robokudo/behaviours/action_server_checks.py:47 (ActionServerActive.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:91 (ActionServerCheck.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:135 (ActionServerNoPreemptRequest.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:175 (AbortGoal.__init__)`, `robokudo/src/robokudo/behaviours/action_server_checks.py:218 (RunningUntilExceptionHandled.__init__)`

#### `ActionServerPresentAndDone.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/behaviours/action_server_checks.py:L263-L289`](../../../../../../robokudo/src/robokudo/behaviours/action_server_checks.py#L263-L289) (27 LOC)

```python
def update(self) -> Status
```

**Explanation:** Checks the `Blackboard` for `QUERY_SERVER` and `QUERY_SERVER_IN_PIPELINE`, succeeding immediately if no action server is active in the pipeline. When an action server is present, returns `Status.RUNNING` while a blackboard exception is awaiting delivery or `action_server.is_active()` is still true, gating subsequent perception loops until the current ROS query finishes.

**Returns:** `Status`

**Implementation Details:**
- Key calls: `action_server.is_active`, `logger.info`, `has_blackboard_exception`, `get_blackboard_exception`, `logger.debug`, `blackboard.get`, `blackboard.exists`, `Blackboard`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `Behaviour.update`
