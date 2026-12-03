[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.annotators.pipeline_trigger`

- **Source:** [`robokudo/src/robokudo/annotators/pipeline_trigger.py`](../../../../../../robokudo/src/robokudo/annotators/pipeline_trigger.py) (64 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 2 total functions/methods (2 active, 0 test-only, 0 unreferenced)

## Overview

Implements `PipelineTrigger`, a `BaseAnnotator` flow-control gate that returns `Status.RUNNING` until the blackboard `pipeline_trigger` flag is set (e.g., via Spacebar in `CVVisualizer`), then clears the flag and returns `Status.SUCCESS` to step the pipeline forward by one frame.

> **Module docstring:** Pipeline execution control through triggers.

This module provides an annotator for:

* Controlling pipeline execution with triggers
* Waiting for external signals via blackboard
* Resetting trigger state after activation

> **Note:**
   The pipeline will remain in RUNNING state until triggered.

## Contents

- **Classes:** [`PipelineTrigger`](#class-pipelinetrigger) (2 methods)

## Classes

### Class `PipelineTrigger`

**Source:** [`robokudo/src/robokudo/annotators/pipeline_trigger.py:L23-L64`](../../../../../../robokudo/src/robokudo/annotators/pipeline_trigger.py#L23-L64) | **Bases:** `BaseAnnotator` | **Class references:** 4 prod, 0 test

Pipeline execution controller using triggers.

This annotator basically gives you a way to wait for a 'trigger'
before a pipeline should start.
It basically just returns RUNNING until it received the trigger from the blackboard.

> **Note:**
   The trigger is accessed via "pipeline_trigger" on the blackboard.

#### `PipelineTrigger.__init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/pipeline_trigger.py:L35-L41`](../../../../../../robokudo/src/robokudo/annotators/pipeline_trigger.py#L35-L41) (7 LOC)

```python
def __init__(self, name: str='PipelineTrigger') -> None
```

**Explanation:** Initialize the pipeline trigger.

**Parameters:**
- `name`: `str` = `'PipelineTrigger'` — Name of this annotator instance

**Returns:** `None`

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().__init__`, `super`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (robokudo.annotators.core.BaseAnnotator.__init__) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.__init__`

#### `PipelineTrigger.update`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`robokudo/src/robokudo/annotators/pipeline_trigger.py:L43-L64`](../../../../../../robokudo/src/robokudo/annotators/pipeline_trigger.py#L43-L64) (22 LOC)

```python
def update(self) -> Status
```

**Explanation:** Check trigger state and control pipeline execution.

The method:

* Reads trigger state from blackboard
* Returns SUCCESS if triggered
* Resets trigger to False
* Returns RUNNING if not triggered

**Returns:** `Status` — SUCCESS if triggered, RUNNING otherwise

**Implementation Details:**
- Key calls: `blackboard.set`, `blackboard.get`, `Blackboard`, `logger.debug`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (Behaviour.update) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `robokudo.annotators.core.BaseAnnotator.update`, `Behaviour.update`
