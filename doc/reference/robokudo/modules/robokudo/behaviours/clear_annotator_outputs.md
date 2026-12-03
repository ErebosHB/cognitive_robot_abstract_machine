[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.behaviours.clear_annotator_outputs`

- **Source:** [`robokudo/src/robokudo/behaviours/clear_annotator_outputs.py`](../../../../../../robokudo/src/robokudo/behaviours/clear_annotator_outputs.py) (46 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Implements `ClearAnnotatorOutputs`, a `py_trees` housekeeping behavior that resets the current pipeline's `AnnotatorOutputs` map inside the blackboard's `annotator_output_pipeline_map_buffer` at the start of each perception cycle.

> **Module docstring:** Behaviour that resets the visualization outputs of a pipeline's annotators.

## Contents

- **Classes:** [`ClearAnnotatorOutputs`](#class-clearannotatoroutputs) (2 methods)

## Classes

### Class `ClearAnnotatorOutputs`

**Source:** [`robokudo/src/robokudo/behaviours/clear_annotator_outputs.py:L20-L46`](../../../../../../robokudo/src/robokudo/behaviours/clear_annotator_outputs.py#L20-L46) | **Bases:** `Behaviour` | **Decorators:** `@dataclass(eq=False, kw_only=True)` | **Class references:** 13 prod, 7 test

Clears the annotator outputs of the nearest pipeline it is part of.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | `'ClearAnnotatorOutputs'` | The name of this behaviour in the behaviour tree. |

#### `ClearAnnotatorOutputs.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`robokudo/src/robokudo/behaviours/clear_annotator_outputs.py:L30-L31`](../../../../../../robokudo/src/robokudo/behaviours/clear_annotator_outputs.py#L30-L31) (2 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Dataclass post-initialization hook that calls `py_trees.behaviour.Behaviour.__init__(self.name)` to register the behavior node's display name.

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `ClearAnnotatorOutputs.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/behaviours/clear_annotator_outputs.py:L33-L46`](../../../../../../robokudo/src/robokudo/behaviours/clear_annotator_outputs.py#L33-L46) (14 LOC)

```python
def update(self) -> Status
```

**Explanation:** Fetches `annotator_output_pipeline_map_buffer` from the `Blackboard`, locates the enclosing `Pipeline` ancestor via `find_parent_of_type` (raising `ParentPipelineMissing` if absent), clears that pipeline's `AnnotatorOutputs` dictionary via `clear_outputs()`, and returns `Status.SUCCESS`.

**Returns:** `Status`

**Implementation Details:**
- Key calls: `annotator_outputs.clear_outputs`, `ParentPipelineMissing`, `robokudo.utils.tree.find_parent_of_type`, `blackboard.get`, `Blackboard`, `logger.debug`
- Raises: `ParentPipelineMissing`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `Behaviour.update`
- Test references: `test/robokudo_test/test_behaviours_clear_annotator_outputs.py:28 (TestClearAnnotatorOutputs.test_raises_without_parent_pipeline)`
