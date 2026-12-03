[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.statechart.perception_frame_context`

- **Source:** [`robokudo/src/robokudo/statechart/perception_frame_context.py`](../../../../../../robokudo/src/robokudo/statechart/perception_frame_context.py) (51 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 1 classes, 0 top-level functions, 1 total functions/methods (0 active, 1 test-only, 0 unreferenced)

## Overview

Defines `PerceptionFrameContext`, a `cramph.context.ContextExtension` carrying the live `CAS` and monotonic `perception_frame_count` for a RoboKudo statechart. Its `replace_perception_frame` method swaps in newly captured `CAS` instances without disrupting threaded nodes still finishing an older frame.

> **Module docstring:** The context extension that holds the perception frame the nodes of a RoboKudo statechart
work on: the CAS of the latest capture.

## Contents

- **Classes:** [`PerceptionFrameContext`](#class-perceptionframecontext) (1 methods)

## Classes

### Class `PerceptionFrameContext`

**Source:** [`robokudo/src/robokudo/statechart/perception_frame_context.py:L20-L51`](../../../../../../robokudo/src/robokudo/statechart/perception_frame_context.py#L20-L51) | **Bases:** `ContextExtension` | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 10 test

Holds the CAS of the current perception frame of a statechart, which the node that
captures a frame replaces.

> **Note:** The CAS lives in the process that ticks the statechart and is never
    serialized with it.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `cas` | `CAS` | `field(default_factory=CAS)` | The CAS of the current perception frame; an empty one until the first capture. |
| `perception_frame_count` | `int` | `field(default=0, init=False)` | How many perception frames `replace_perception_frame` made current; the CAS of the latest one has this as its id. |

#### `PerceptionFrameContext.replace_perception_frame`

- **Kind:** `method` | **Usage:** 🟡 Test-Only | **Source:** [`robokudo/src/robokudo/statechart/perception_frame_context.py:L40-L51`](../../../../../../robokudo/src/robokudo/statechart/perception_frame_context.py#L40-L51) (12 LOC)

```python
def replace_perception_frame(self, *, cas: CAS) -> None
```

**Explanation:** Replace the current perception frame with the one of `cas`, giving `cas` the
next id.

A node that still works on the CAS it took before keeps working on that one.

**Parameters:**
- `cas`: `CAS` — The CAS of the new perception frame, filled by its capture.

**Returns:** `None`

**Implementation Details:**
- Mutates state: `self.cas`, `self.perception_frame_count`

**Usage & Call Sites:**
- Status: **🟡 Test-Only** — Referenced only in tests (4 test sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 4)
- Test references: `test/robokudo_test/test_statechart/_annotator_mimics.py:170 (NodeCapturingAPerceptionFrame.on_tick)`, `test/robokudo_test/test_statechart/test_perception_frames.py:53 (test_a_new_perception_frame_makes_its_cas_current)`, `test/robokudo_test/test_statechart/test_perception_frames.py:63 (test_every_new_perception_frame_takes_the_next_id)`, `test/robokudo_test/test_statechart/test_perception_frames.py:64 (test_every_new_perception_frame_takes_the_next_id)`
