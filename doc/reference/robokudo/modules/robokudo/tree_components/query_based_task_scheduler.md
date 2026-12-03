[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.tree_components.query_based_task_scheduler`

- **Source:** [`robokudo/src/robokudo/tree_components/query_based_task_scheduler.py`](../../../../../../robokudo/src/robokudo/tree_components/query_based_task_scheduler.py) (100 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Implements `QueryBasedScheduler` (`TaskSchedulerBase`, `BaseAnnotator`), a dynamic behavior-tree scheduler that reads `CASViews.QUERY`, selects a task key via a user-supplied `filter_fn`, and dynamically attaches the matching perception subtree sequence.

> **Module docstring:** Query-based task scheduling for behavior trees.

This module provides a task scheduler that uses queries in the CAS (Common Analysis
Structure) to determine which perception subtree to execute. It allows dynamic selection
of perception pipelines based on the current query state.

Original implementation by Malte Huerkamp.

## Contents

- **Classes:** [`QueryBasedScheduler`](#class-querybasedscheduler) (3 methods)

## Classes

### Class `QueryBasedScheduler`

**Source:** [`robokudo/src/robokudo/tree_components/query_based_task_scheduler.py:L24-L100`](../../../../../../robokudo/src/robokudo/tree_components/query_based_task_scheduler.py#L24-L100) | **Bases:** `TaskSchedulerBase`, `BaseAnnotator` | **Class references:** 0 prod, 2 test

A Task Scheduler that checks the active Query in the CAS to infer which perception
subtree to execute. You can apply a function to infer per use-case which perception
tree you want to incorporate.

Original implementation by Malte Huerkamp

:ivar tasks: Dictionary mapping task identifiers to behavior trees
:ivar filter_fn: Function that maps queries to task identifiers

#### `QueryBasedScheduler.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/tree_components/query_based_task_scheduler.py:L41-L63`](../../../../../../robokudo/src/robokudo/tree_components/query_based_task_scheduler.py#L41-L63) (23 LOC)

```python
def __init__(self, name: str='QueryBasedScheduler', tasks: dict[str, Composite] | None=None, filter_fn: Callable[[Query.Goal], str] | None=None) -> None
```

**Explanation:** Initialize the query-based scheduler.

Tasks should be a dict with key='task-identifier' and value a
py_trees.Behaviour)

    of the subtree to include. This function will receive the CASViews.QUERY and
    can then decide which subtree identifier is the desired one.

**Parameters:**
- `name`: `str` = `'QueryBasedScheduler'` — Name of the scheduler node
- `tasks`: `dict[str, Composite] | None` = `None` — Dictionary mapping task IDs to behavior trees
- `filter_fn`: `Callable[[Query.Goal], str] | None` = `None`

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.filter_fn`, `self.tasks`
- Key calls: `dict`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.tree_components.task_scheduler.TaskSchedulerBase.__init__, robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `robokudo.tree_components.task_scheduler.TaskSchedulerBase.__init__`, `robokudo.annotators.core.BaseAnnotator.__init__`
- Test references: `test/robokudo_test/test_tree_components.py:27 (DummyBehaviour.__init__)`

#### `QueryBasedScheduler.setup`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/tree_components/query_based_task_scheduler.py:L65-L71`](../../../../../../robokudo/src/robokudo/tree_components/query_based_task_scheduler.py#L65-L71) (7 LOC)

```python
def setup(self, **kwargs: Any) -> bool
```

**Explanation:** Set up all task trees.

**Parameters:**
- `**kwargs`: `Any`

**Returns:** `bool` — Returns `True`.

**Implementation Details:**
- Key calls: `setup_with_descendants_on_behavior`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.setup, robokudo.annotators.core.BaseAnnotator.setup) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `Behaviour.setup`, `robokudo.annotators.core.BaseAnnotator.setup`
- Test references: `test/robokudo_test/test_tree_components.py:101 (TestTreeComponents.test_query_based_scheduler)`

#### `QueryBasedScheduler.plan_new_job`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/tree_components/query_based_task_scheduler.py:L73-L100`](../../../../../../robokudo/src/robokudo/tree_components/query_based_task_scheduler.py#L73-L100) (28 LOC)

```python
def plan_new_job(self) -> Sequence | None
```

**Explanation:** Dynamic behavior-tree scheduler hook that selects a perception sub-pipeline matching the active query in the `CAS`. Reads `CASViews.QUERY`, maps it to a `task_key` via `self.filter_fn(query)`, looks up `self.tasks[task_key]` (returning `None` if no pipeline is registered for that key), wraps the matching behavior elements inside a fresh `Sequence("Task", memory=True)` using `add_child_to_parent`, and returns the constructed job sequence.

**Contract (Docstring):** Plan the next job based on the current query.

This method:
* Gets the current query from CAS
* Uses filter_fn to determine which task to run
* Creates a new sequence with the selected task

**Returns:** `Sequence | None` — New job sequence containing selected task, or None if no task found

**Implementation Details:**
- Key calls: `add_child_to_parent`, `self.tasks.keys`, `logger.debug`, `logger.info`, `self.filter_fn`, `self.get_cas().get`, `self.get_cas`, `Sequence`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.tree_components.task_scheduler.TaskSchedulerBase.plan_new_job) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.tree_components.task_scheduler.TaskSchedulerBase.plan_new_job`
