[Master Index](../../../README.md) / [Package Guide (`coraplex`)](../../README.md)

# Module `coraplex.ticked_node`

- **Source:** [`coraplex/src/coraplex/ticked_node.py`](../../../../../coraplex/src/coraplex/ticked_node.py) (28 lines)
- **Package / Subpackage:** `coraplex`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines `CoraplexTickedNode`, the thin `StatechartNode` base class inherited first by every `coraplex` ticked node (`Action`, `PerceptionTask`, etc.) to set `ticking_framework = Framework.CORAPLEX`.

> **Module docstring:** The base class of the nodes coraplex ticks, which names coraplex as their framework.

## Contents

- **Classes:** [`CoraplexTickedNode`](#class-coraplextickednode) (0 methods)

## Classes

### Class `CoraplexTickedNode`

**Source:** [`coraplex/src/coraplex/ticked_node.py:L14-L28`](../../../../../coraplex/src/coraplex/ticked_node.py#L14-L28) | **Bases:** `StatechartNode` | **Decorators:** `@dataclass(eq=False, repr=False, kw_only=True)` | **Class references:** 4 prod, 0 test

A node that coraplex ticks, which every node class of coraplex inherits apart from
the terminal nodes, see `cramph.node.TerminalNode`.

> **Warning:**
    A subclass lists this class before every other base that derives from
    `cramph.node.StatechartNode`, since a dataclass takes a field's default
    from the first such base.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `ticking_framework` | `Framework \| None` | `Framework.CORAPLEX` | Coraplex, see `cramph.node.StatechartNode.ticking_framework`. |

*No methods defined directly on this class (pure data/enum/marker class).*
