[Master Index](../../../README.md) / [Package Guide (`giskardpy`)](../../README.md)

# Module `giskardpy.ticked_node`

- **Source:** [`giskardpy/src/giskardpy/ticked_node.py`](../../../../../giskardpy/src/giskardpy/ticked_node.py) (28 lines)
- **Package / Subpackage:** `giskardpy`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines `GiskardTickedNode`, the base `cramph.node.StatechartNode` subclass inherited by every non-terminal `giskardpy` motion statechart node. It defaults `ticking_framework` to `Framework.GISKARDPY` so `cramph` executors know which nodes must be ticked inside Giskard's control loop, requiring subclasses to list it before any other `StatechartNode` base so dataclass field defaults resolve properly.

> **Module docstring:** The base class of the nodes Giskard ticks, which names Giskard as their framework.

## Contents

- **Classes:** [`GiskardTickedNode`](#class-giskardtickednode) (0 methods)

## Classes

### Class `GiskardTickedNode`

**Source:** [`giskardpy/src/giskardpy/ticked_node.py:L14-L28`](../../../../../giskardpy/src/giskardpy/ticked_node.py#L14-L28) | **Bases:** `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 15 prod, 0 test

A node that Giskard ticks, which every node class of giskardpy inherits apart from
the terminal nodes, see `cramph.node.TerminalNode`.

> **Warning:**
    A subclass lists this class before every other base that derives from
    `cramph.node.StatechartNode`, since a dataclass takes a field's default
    from the first such base.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ticking_framework` | `Framework \| None` | `Framework.GISKARDPY` | Giskard, see `cramph.node.StatechartNode.ticking_framework`. |

*No methods defined directly on this class (pure data/enum/marker class).*
