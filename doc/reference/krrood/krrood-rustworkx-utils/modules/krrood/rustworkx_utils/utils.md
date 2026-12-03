[Master Index](../../../../../README.md) / [Package Guide (`krrood/krrood-rustworkx-utils`)](../../../README.md)

# Module `krrood.rustworkx_utils.utils`

- **Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/utils.py`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/utils.py) (9 lines)
- **Package / Subpackage:** `krrood/krrood-rustworkx-utils`
- **Definitions:** 1 classes, 0 top-level functions, 0 total functions/methods (0 active, 0 test-only, 0 unreferenced)

## Overview

Minimal utility module defining the `ColorLegend` dataclass (`name: str = "Other"`, `color: str = "white"`) attached to `RWXNode` instances to categorize and color-code nodes in `GraphVisualizer` diagrams and legends.

## Contents

- **Classes:** [`ColorLegend`](#class-colorlegend) (0 methods)

## Classes

### Class `ColorLegend`

**Source:** [`krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/utils.py:L7-L9`](../../../../../../../krrood/krrood-rustworkx-utils/src/krrood/rustworkx_utils/utils.py#L7-L9) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 7 prod, 4 test

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | `field(default='Other')` |  |
| `color` | `str` | `field(default='white')` |  |

*No methods defined directly on this class (pure data/enum/marker class).*
