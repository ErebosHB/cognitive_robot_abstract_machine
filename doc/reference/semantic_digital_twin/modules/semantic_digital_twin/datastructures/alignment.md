[Master Index](../../../../README.md) / [Package Guide (`semantic_digital_twin`)](../../../README.md)

# Module `semantic_digital_twin.datastructures.alignment`

- **Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/alignment.py`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/alignment.py) (27 lines)
- **Package / Subpackage:** `semantic_digital_twin`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Defines `AlignmentPair`, a dataclass pairing two normal vectors that a tool or manipulation motion constrains to remain aligned.

> **Module docstring:** Pairs of normals a tool motion keeps aligned.

## Contents

- **Classes:** [`AlignmentPair`](#class-alignmentpair) (0 methods)

## Classes

### Class `AlignmentPair`

**Source:** [`semantic_digital_twin/src/semantic_digital_twin/datastructures/alignment.py:L13-L27`](../../../../../../semantic_digital_twin/src/semantic_digital_twin/datastructures/alignment.py#L13-L27) | **Decorators:** `@dataclass` | **Class references:** 16 prod, 2 test

A pair of normals that should be aligned during a tool motion: the normal of the
tool tip and the normal of the target it acts on.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `tip_normal` | `Vector3` | *(required)* | The normal of the tool tip, expressed in the tool's frame. |
| `reference_normal` | `Vector3` | *(required)* | The normal of the target, expressed in the target's frame. |

*No methods defined directly on this class (pure data/enum/marker class).*
