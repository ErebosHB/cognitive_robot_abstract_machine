[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.tree`

- **Source:** [`robokudo/src/robokudo/utils/tree.py`](../../../../../../robokudo/src/robokudo/utils/tree.py) (252 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 0 classes, 11 top-level functions, 11 total functions/methods (8 active, 3 test-only, 0 unreferenced)

## Overview

Provides `py_trees` graph traversal and construction helpers used throughout RoboKudo: type-excluding post-order iteration (`behavior_iterate_except_type`), ancestor/descendant search (`find_parent_of_type`, `find_children_with_name`, `find_root`), scoped naming (`get_scoped_list_of_names`, `get_scoped_name`), recursive setup (`setup_with_descendants_rk`, `setup_with_descendants_on_behavior`), parent pointer repair, and safe child attachment.

> **Module docstring:** Behavior tree utilities for RoboKudo.

This module provides helper functions for working with py_trees behavior trees.
It supports:

* Traversing trees while excluding certain node types
* Finding nodes by type or name
* Setting up trees and their descendants
* Managing parent-child relationships
* Generating scoped names for behaviors

Dependencies:

* py_trees for behavior tree functionality
* py_trees_ros for ROS integration

## Contents

- **Top-Level Functions:** [`behavior_iterate_except_type`](#behavior_iterate_except_type), [`find_parent_of_type`](#find_parent_of_type), [`find_children_with_name`](#find_children_with_name), [`get_scoped_list_of_names`](#get_scoped_list_of_names), [`get_scoped_name`](#get_scoped_name), [`setup_with_descendants_rk`](#setup_with_descendants_rk), [`setup_with_descendants_on_behavior`](#setup_with_descendants_on_behavior), [`fix_parent_relationship_of_childs`](#fix_parent_relationship_of_childs), [`find_root`](#find_root), [`add_child_to_parent`](#add_child_to_parent), [`add_children_to_parent`](#add_children_to_parent)

## Top-Level Functions

### `behavior_iterate_except_type`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/tree.py:L31-L63`](../../../../../../robokudo/src/robokudo/utils/tree.py#L31-L63) (33 LOC)

```python
def behavior_iterate_except_type(tree: Behaviour, child_type: type, direct_descendants: bool=False, include_tree: bool=False) -> Generator[Behaviour, None, None]
```

**Explanation:** Post-order `py_trees` traversal generator mirroring `Behaviour.iterate()` while pruning any child subtree whose instance matches `child_type`. Iterates `tree.children`, skips instances of `child_type`, recurses into remaining children unless `direct_descendants` is `True`, and optionally yields `tree` itself at the end when `include_tree` is enabled (currently `TEST_ONLY`).

**Contract (Docstring):** Generator similar to Behavior.iterate().

But this one doesn't traverse nodes of a specific type. It also traverses in a post-order manner like Behavior.iterate().
@param include_tree will control if you want to include 'tree' itself in the enumeration,
like it is done in Behavior.iterate()

**Parameters:**
- `tree`: `Behaviour` — Root behavior to start iteration from
- `child_type`: `type` — Node type to exclude from iteration
- `direct_descendants`: `bool` = `False` — Only iterate over direct children, defaults to False
- `include_tree`: `bool` = `False` — Include root node in iteration, defaults to False

**Returns:** `Generator[Behaviour, None, None]` — Generator yielding behavior nodes

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Recursive implementation.
- Key calls: `isinstance`, `behavior_iterate_except_type`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/robokudo_test/test_utils_tree.py:318 (TestUtilsTree.test_behaviour_iterate_except_type_basic)`, `test/robokudo_test/test_utils_tree.py:350 (TestUtilsTree.test_behaviour_iterate_except_type_with_tree)`, `test/robokudo_test/test_utils_tree.py:383 (TestUtilsTree.test_behaviour_iterate_except_type_direct_descendants)`, `test/robokudo_test/test_utils_tree.py:413 (TestUtilsTree.test_behaviour_iterate_except_type_exclude_type)`

### `find_parent_of_type`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/tree.py:L69-L84`](../../../../../../robokudo/src/robokudo/utils/tree.py#L69-L84) (16 LOC)

```python
def find_parent_of_type(behaviour: Behaviour, parent_type: type[T]) -> T | None
```

**Explanation:** Traverse the given behaviour up until we either hit the top of the tree or find a
node of type parent_type.

**Parameters:**
- `behaviour`: `Behaviour` — Starting behavior node
- `parent_type`: `type[T]` — Type of parent to find

**Returns:** `T | None` — First parent of specified type, or None if not found

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 5)
- Intra-package callers: `robokudo/src/robokudo/annotators/core.py:248 (BaseAnnotator.get_parent_pipeline)`
- Test references: `test/robokudo_test/test_utils_tree.py:50 (TestUtilsTree.test_find_going_upwards_type)`, `test/robokudo_test/test_utils_tree.py:54 (TestUtilsTree.test_find_going_upwards_type)`, `test/robokudo_test/test_utils_tree.py:56 (TestUtilsTree.test_find_going_upwards_type)`, `test/robokudo_test/test_utils_tree.py:62 (TestUtilsTree.test_find_going_upwards_type)`, `test/robokudo_test/test_utils_tree.py:64 (TestUtilsTree.test_find_going_upwards_type)`

### `find_children_with_name`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/tree.py:L87-L104`](../../../../../../robokudo/src/robokudo/utils/tree.py#L87-L104) (18 LOC)

```python
def find_children_with_name(composite: Composite, name: str, direct_descendants: bool=False) -> Behaviour | None
```

**Explanation:** Iterate() the given composite over its children and return the first child with
child.name == name.

**Parameters:**
- `composite`: `Composite` — Parent node to search in
- `name`: `str` — Name to search for
- `direct_descendants`: `bool` = `False` — Only search direct children, defaults to False

**Returns:** `Behaviour | None` — First child with matching name, or None if not found

**Implementation Details:**
- Key calls: `composite.iterate`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (6 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 6)
- Test references: `test/robokudo_test/test_utils_tree.py:76 (TestUtilsTree.test_find_children_with_name)`, `test/robokudo_test/test_utils_tree.py:77 (TestUtilsTree.test_find_children_with_name)`, `test/robokudo_test/test_utils_tree.py:78 (TestUtilsTree.test_find_children_with_name)`, `test/robokudo_test/test_utils_tree.py:80 (TestUtilsTree.test_find_children_with_name)`, `test/robokudo_test/test_utils_tree.py:83 (TestUtilsTree.test_find_children_with_name)` (+1 more)

### `get_scoped_list_of_names`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/tree.py:L107-L135`](../../../../../../robokudo/src/robokudo/utils/tree.py#L107-L135) (29 LOC)

```python
def get_scoped_list_of_names(behaviour: Behaviour, scoping_behaviour_type: type) -> list[str]
```

**Explanation:** Constructs a root-to-leaf list of node names representing the enclosing hierarchy of `behaviour` filtered by ancestor type `scoping_behaviour_type`. Starts with `[behaviour.name]`, walks `parent` pointers upward appending every ancestor whose exact `type(current_parent) == scoping_behaviour_type`, and reverses the list before returning.

**Contract (Docstring):** This method can generate behaviour names which represent the structure of the tree.
For that, we can prefix (or scope) the name of the input behaviour with a scoping behaviour parent.
Imagine a tree like this:
  Sequence ("Z")
   |
  Sequence ("Y")
   |
  Behaviour ("B")

Then get_scoped_list(b,Sequence) would return a list of the instances [B,Y,Z]

**Parameters:**
- `behaviour`: `Behaviour` — Starting behavior node
- `scoping_behaviour_type`: `type` — Type of ancestors to include

**Returns:** `list[str]` — List of behavior names from root to leaf

**Implementation Details:**
- Key calls: `list_of_names.reverse`, `type`, `list_of_names.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 3)
- Intra-package callers: `robokudo/src/robokudo/utils/tree.py:151 (get_scoped_name)`
- Test references: `test/robokudo_test/test_utils_tree.py:102 (TestUtilsTree.test_scoped_list_tree)`, `test/robokudo_test/test_utils_tree.py:123 (TestUtilsTree.test_scoped_list_tree_deeper)`, `test/robokudo_test/test_utils_tree.py:133 (TestUtilsTree.test_scoped_list_single_behaviour)`

### `get_scoped_name`

- **Kind:** `function` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/utils/tree.py:L138-L151`](../../../../../../robokudo/src/robokudo/utils/tree.py#L138-L151) (14 LOC)

```python
def get_scoped_name(behaviour: Behaviour, scoping_behaviour_type: type, delimiter: str='/') -> str
```

**Explanation:** Get scoped name string for behavior.

Joins ancestor names with delimiter to create a scoped name.

**Parameters:**
- `behaviour`: `Behaviour` — Starting behavior node
- `scoping_behaviour_type`: `type` — Type of ancestors to include
- `delimiter`: `str` = `'/'` — String to join names with, defaults to "/"

**Returns:** `str` — Delimited string of ancestor names

**Implementation Details:**
- Key calls: `delimiter.join`, `get_scoped_list_of_names`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (3 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Test references: `test/robokudo_test/test_utils_tree.py:107 (TestUtilsTree.test_scoped_list_tree)`, `test/robokudo_test/test_utils_tree.py:127 (TestUtilsTree.test_scoped_list_tree_deeper)`, `test/robokudo_test/test_utils_tree.py:137 (TestUtilsTree.test_scoped_list_single_behaviour)`

### `setup_with_descendants_rk`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/tree.py:L154-L165`](../../../../../../robokudo/src/robokudo/utils/tree.py#L154-L165) (12 LOC)

```python
def setup_with_descendants_rk(tree: BehaviourTree, setup_timeout: float=0) -> None
```

**Explanation:** Set up ROS behavior tree and all descendants.

Call setup(0) on all children of tree.root

**Parameters:**
- `tree`: `BehaviourTree` — A BehaviourTree which already constains all trees that should be setup'ed during startup.
- `setup_timeout`: `float` = `0` — Timeout value that is passed to the setup of each child.

**Returns:** `None` — Result of setup operation

**Implementation Details:**
- Key calls: `setup_with_descendants_on_behavior`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/utils/tree_execution.py:130 (run_tree_once)`, `robokudo/src/robokudo/utils/tree_execution.py:172 (run_tree_until_successful_cas_count)`
- Test references: `test/robokudo_test/test_utils_tree.py:291 (TestUtilsTree.test_setup_with_descendants_rk)`

### `setup_with_descendants_on_behavior`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/tree.py:L168-L182`](../../../../../../robokudo/src/robokudo/utils/tree.py#L168-L182) (15 LOC)

```python
def setup_with_descendants_on_behavior(tree: Behaviour, setup_timeout: float=0) -> None
```

**Explanation:** Set up behavior tree node and all descendants.

Call setup(0) on all children of tree

**Parameters:**
- `tree`: `Behaviour` — A Behaviour, which might also be a composition
- `setup_timeout`: `float` = `0` — Timeout value that is passed to the setup of each child.

**Returns:** `None`

**Implementation Details:**
- Key calls: `tree.setup`, `child.iterate`, `node.setup`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/process.py:207 (RoboKudo.start)`, `robokudo/src/robokudo/tree_components/query_based_task_scheduler.py:70 (QueryBasedScheduler.setup)`, `robokudo/src/robokudo/tree_components/task_scheduler.py:162 (IterativeTaskScheduler.setup)`, `robokudo/src/robokudo/utils/tree.py:165 (setup_with_descendants_rk)`
- Test references: `test/robokudo_test/test_utils_tree.py:264 (TestUtilsTree.test_setup_with_descendants_on_behaviour)`

### `fix_parent_relationship_of_childs`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/tree.py:L185-L199`](../../../../../../robokudo/src/robokudo/utils/tree.py#L185-L199) (15 LOC)

```python
def fix_parent_relationship_of_childs(behavior: Behaviour) -> None
```

**Explanation:** Fix parent references in behavior tree.

Iterate top-down over this tree and reset the parent relationship for all childs.
This may be required if you dynamically assign the same instance of a Behavior Tree
node into different parts of the BT or also have the same instance in multiple
individual Behavior Trees.

**Parameters:**
- `behavior`: `Behaviour` — The behavior to start with. This is typically the root node of the tree you need to "repair"

**Returns:** `None`

**Implementation Details:**
- Recursive implementation.
- Key calls: `fix_parent_relationship_of_childs`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/tree_components/task_scheduler.py:113 (TaskSchedulerBase.update)`, `robokudo/src/robokudo/tree_components/task_scheduler.py:179 (IterativeTaskScheduler.plan_new_job)`
- Test references: `test/robokudo_test/test_utils_tree.py:240 (TestUtilsTree.test_fix_parent_relationship_of_childs)`

### `find_root`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/tree.py:L202-L216`](../../../../../../robokudo/src/robokudo/utils/tree.py#L202-L216) (15 LOC)

```python
def find_root(behavior: Behaviour) -> Behaviour
```

**Explanation:** Find the root of this behavior tree.

**Parameters:**
- `behavior`: `Behaviour` — The behaviour to start searching from.

**Returns:** `Behaviour` — The root node of the tree

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `robokudo/src/robokudo/tree_components/render_dot.py:45 (render_now)`
- Test references: `test/robokudo_test/test_utils_tree.py:211 (TestUtilsTree.test_find_root)`

### `add_child_to_parent`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/tree.py:L219-L239`](../../../../../../robokudo/src/robokudo/utils/tree.py#L219-L239) (21 LOC)

```python
def add_child_to_parent(parent: Composite, child: Behaviour) -> uuid.UUID
```

**Explanation:** Adds the given child to the parent composite node.

Add a child. In contrast to the standard add_child method of py_trees, this version
does not check if the parent is already set. This is currently required in dynamic
PPT selection during runtime, where subtrees are (re-)introduces based on runtime
queries.

**Parameters:**
- `parent`: `Composite` — the composite node to add child to
- `child`: `Behaviour` — child to add

**Returns:** `uuid.UUID` — unique id of the child

**Implementation Details:**
- Key calls: `parent.children.append`, `isinstance`, `TypeError`, `'children must be behaviours, but you passed in {}'.format`, `type`
- Raises: `TypeError` (if the child is not an instance of `Behaviour`)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/tree_components/query_based_task_scheduler.py:99 (QueryBasedScheduler.plan_new_job)`, `robokudo/src/robokudo/tree_components/task_scheduler.py:178 (IterativeTaskScheduler.plan_new_job)`, `robokudo/src/robokudo/utils/tree.py:251 (add_children_to_parent)`
- Test references: `test/robokudo_test/test_utils_tree.py:152 (TestUtilsTree.test_add_child_to_parent)`, `test/robokudo_test/test_utils_tree.py:170 (TestUtilsTree.test_add_child_to_parent_invalid_child)`

### `add_children_to_parent`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/tree.py:L242-L252`](../../../../../../robokudo/src/robokudo/utils/tree.py#L242-L252) (11 LOC)

```python
def add_children_to_parent(parent: Composite, children: list[Behaviour]) -> Behaviour
```

**Explanation:** Append a list of children to the current list.

**Parameters:**
- `parent`: `Composite` — the composite node to add child to
- `children`: `list[Behaviour]` — list of children to add

**Returns:** `Behaviour` — parent node

**Implementation Details:**
- Key calls: `add_child_to_parent`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 2)
- Intra-package callers: `robokudo/src/robokudo/descriptors/analysis_engines/query.py:89 (AnalysisEngine.implementation)`, `robokudo/src/robokudo/descriptors/analysis_engines/task_scheduler.py:53 (AnalysisEngine.implementation)`, `robokudo/src/robokudo/descriptors/analysis_engines/task_scheduler.py:57 (AnalysisEngine.implementation)`
- Test references: `test/robokudo_test/test_utils_tree.py:186 (TestUtilsTree.test_add_children_to_parent)`, `test/robokudo_test/test_utils_tree.py:235 (TestUtilsTree.test_fix_parent_relationship_of_childs)`
