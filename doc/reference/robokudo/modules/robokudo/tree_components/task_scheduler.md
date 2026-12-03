[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.tree_components.task_scheduler`

- **Source:** [`robokudo/src/robokudo/tree_components/task_scheduler.py`](../../../../../../robokudo/src/robokudo/tree_components/task_scheduler.py) (186 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 2 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Defines `TaskSchedulerBase` (an abstract behavior placed as the first child of a `Sequence` that swaps its second sibling with the dynamically planned job returned by `plan_new_job`) and `IterativeTaskScheduler` (which cycles repeatedly through a list of subtrees).

> **Module docstring:** Base classes of task schedulers, which arrange the behaviours of a job in a behaviour
tree while it runs.

## Contents

- **Classes:** [`TaskSchedulerBase`](#class-taskschedulerbase) (4 methods), [`IterativeTaskScheduler`](#class-iterativetaskscheduler) (3 methods)

## Classes

### Class `TaskSchedulerBase`

**Source:** [`robokudo/src/robokudo/tree_components/task_scheduler.py:L25-L116`](../../../../../../robokudo/src/robokudo/tree_components/task_scheduler.py#L25-L116) | **Bases:** `Behaviour`, `ABC` | **Class references:** 3 prod, 1 test

Base class for task scheduling behaviors.

Arranges known behaviours dynamically. It has to be the first child of a sequence
whose second child is the job sequence it fills:

.. code-block:: text

              JOB_SCHEDULING [SEQUENCE]
             /             |
      JOB_SCHEDULER      JOB [SEQUENCE]
                           |

#### `TaskSchedulerBase.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/tree_components/task_scheduler.py:L40-L53`](../../../../../../robokudo/src/robokudo/tree_components/task_scheduler.py#L40-L53) (14 LOC)

```python
def __init__(self, name: str='TaskSchedulerBase') -> None
```

**Explanation:** Initialize the task scheduler.

**Parameters:**
- `name`: `str` = `'TaskSchedulerBase'` — Name of the scheduler node

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.fix_parent_relationships_after_plan`
- Key calls: `logger.debug`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Overridden by: `robokudo.tree_components.query_based_task_scheduler.QueryBasedScheduler.__init__`, `robokudo.tree_components.task_scheduler.IterativeTaskScheduler.__init__`
- Intra-package callers: `robokudo/src/robokudo/tree_components/query_based_task_scheduler.py:59 (QueryBasedScheduler.__init__)`, `robokudo/src/robokudo/tree_components/task_scheduler.py:138 (IterativeTaskScheduler.__init__)`
- Test references: `test/robokudo_test/test_tree_components.py:27 (DummyBehaviour.__init__)`

#### `TaskSchedulerBase.initialise`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/tree_components/task_scheduler.py:L55-L71`](../../../../../../robokudo/src/robokudo/tree_components/task_scheduler.py#L55-L71) (17 LOC)

```python
def initialise(self) -> None
```

**Explanation:** Initialize and validate the tree structure.

Performs sanity checks to ensure the scheduler is in a correctly configured
environment.

**Returns:** `None`

**Implementation Details:**
- Key calls: `isinstance`, `logger.debug`
- Raises: `AssertionError` (If parent is not a Sequence or if the first child is not the scheduler)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.initialise) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `Behaviour.initialise`
- Test references: `test/robokudo_test/test_tree_components.py:64 (TestTreeComponents.test_iterative_task_scheduler)`, `test/robokudo_test/test_tree_components.py:99 (TestTreeComponents.test_query_based_scheduler)`

#### `TaskSchedulerBase.plan_new_job`

- **Kind:** `abstractmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/tree_components/task_scheduler.py:L74-L84`](../../../../../../robokudo/src/robokudo/tree_components/task_scheduler.py#L74-L84) (11 LOC)

```python
@abstractmethod
def plan_new_job(self) -> Sequence | None
```

**Explanation:** Get the new job that should be applied by the JobScheduler.

The returned sequence must have intact parent and child relations, also for
behaviour instances that are reused across different sequences.

**Returns:** `Sequence | None` — py_trees.Sequence if it can be computed or None if no plan could be found.

**Implementation Details:**
- Raises: `NotImplementedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overridden by: `robokudo.tree_components.query_based_task_scheduler.QueryBasedScheduler.plan_new_job`, `robokudo.tree_components.task_scheduler.IterativeTaskScheduler.plan_new_job`
- Intra-package callers: `robokudo/src/robokudo/tree_components/task_scheduler.py:100 (TaskSchedulerBase.update)`

#### `TaskSchedulerBase.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/tree_components/task_scheduler.py:L87-L116`](../../../../../../robokudo/src/robokudo/tree_components/task_scheduler.py#L87-L116) (30 LOC)

```python
@catch_and_raise_to_blackboard
def update(self) -> Status
```

**Explanation:** Behavior-tree `update` implementation for dynamic job schedulers residing as the first child of a `Sequence`. Invokes subclass hook `self.plan_new_job()` (raising an exception if no job is returned), evicts any previous scheduled job at `parent.children[1]`, optionally repairs child parent pointers via `fix_parent_relationship_of_childs(new_job)`, appends `new_job` to `parent`, and returns `Status.SUCCESS`.

**Contract (Docstring):** Update the scheduler state.

Called every time the behavior is ticked.

This will happen only once for the job scheduling.

**Returns:** `Status` — SUCCESS if job planned and added, FAILURE otherwise

**Implementation Details:**
- Mutates state: `self.feedback_message`
- Key calls: `parent.add_child`, `fix_parent_relationship_of_childs`, `len`, `parent.remove_child`, `logger.debug`, `Exception`, `self.plan_new_job`, `isinstance`
- Raises: `Exception`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Overrides: `Behaviour.update`
- Test references: `test/robokudo_test/test_tree_components.py:72 (TestTreeComponents.test_iterative_task_scheduler)`, `test/robokudo_test/test_tree_components.py:107 (TestTreeComponents.test_query_based_scheduler)`, `test/robokudo_test/test_tree_components.py:115 (TestTreeComponents.test_query_based_scheduler)`, `test/robokudo_test/test_tree_components.py:123 (TestTreeComponents.test_query_based_scheduler)`

### Class `IterativeTaskScheduler`

**Source:** [`robokudo/src/robokudo/tree_components/task_scheduler.py:L119-L186`](../../../../../../robokudo/src/robokudo/tree_components/task_scheduler.py#L119-L186) | **Bases:** `TaskSchedulerBase` | **Class references:** 2 prod, 2 test

Task scheduler that cycles through a list of subtrees.

A Task Scheduler that cycles iteratively through a list of given subtrees. Repeats
from the beginning after the end of the list is reached.

#### `IterativeTaskScheduler.__init__`

- **Kind:** `dunder` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/tree_components/task_scheduler.py:L127-L148`](../../../../../../robokudo/src/robokudo/tree_components/task_scheduler.py#L127-L148) (22 LOC)

```python
def __init__(self, name: str='IterativeTaskScheduler', tree_list: list[Sequence] | None=None) -> None
```

**Explanation:** Initialize the iterative scheduler.

**Parameters:**
- `name`: `str` = `'IterativeTaskScheduler'` — Name of the scheduler node
- `tree_list`: `list[Sequence] | None` = `None` — List of subtrees to cycle through

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.idx`, `self.tree_list`
- Key calls: `list`, `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `robokudo.tree_components.task_scheduler.TaskSchedulerBase.__init__`
- Polymorphic/dynamic production references: `robokudo/src/robokudo/tree_components/task_scheduler.py:46 (TaskSchedulerBase.__init__)`
- Test references: `test/robokudo_test/test_tree_components.py:27 (DummyBehaviour.__init__)`

#### `IterativeTaskScheduler.setup`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/tree_components/task_scheduler.py:L150-L163`](../../../../../../robokudo/src/robokudo/tree_components/task_scheduler.py#L150-L163) (14 LOC)

```python
def setup(self, *, timeout: float) -> bool
```

**Explanation:** Set up all trees in the list.

> **Note:**
   Since nodes may appear in multiple trees, setup may be called
   multiple times on the same node.

**Parameters:**
- `timeout`: `float` — Maximum time allowed for setup

**Returns:** `bool` — True if setup successful

**Implementation Details:**
- Key calls: `setup_with_descendants_on_behavior`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.setup) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `Behaviour.setup`
- Test references: `test/robokudo_test/test_tree_components.py:66 (TestTreeComponents.test_iterative_task_scheduler)`

#### `IterativeTaskScheduler.plan_new_job`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/tree_components/task_scheduler.py:L165-L186`](../../../../../../robokudo/src/robokudo/tree_components/task_scheduler.py#L165-L186) (22 LOC)

```python
def plan_new_job(self) -> Sequence | None
```

**Explanation:** Plan the next job by selecting the next tree in sequence.

**Returns:** `Sequence | None` — New job sequence with next tree, or None if tree_list empty

**Implementation Details:**
- Mutates state: `self.idx`
- Key calls: `len`, `fix_parent_relationship_of_childs`, `add_child_to_parent`, `Sequence`, `isinstance`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.tree_components.task_scheduler.TaskSchedulerBase.plan_new_job) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.tree_components.task_scheduler.TaskSchedulerBase.plan_new_job`
