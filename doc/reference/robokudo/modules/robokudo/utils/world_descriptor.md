[Master Index](../../../../README.md) / [Package Guide (`robokudo`)](../../../README.md)

# Module `robokudo.utils.world_descriptor`

- **Source:** [`robokudo/src/robokudo/utils/world_descriptor.py`](../../../../../../robokudo/src/robokudo/utils/world_descriptor.py) (32 lines)
- **Package / Subpackage:** `robokudo`
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Provides `load_world_descriptor(annotator)`, a concise helper reading `world_descriptor_ros_pkg` and `world_descriptor_name` from an annotator's descriptor parameters and loading the corresponding `BaseWorldDescriptor` via `ModuleLoader`.

> **Module docstring:** World descriptor utilities for Robokudo.

## Contents

- **Top-Level Functions:** [`load_world_descriptor`](#load_world_descriptor)

## Top-Level Functions

### `load_world_descriptor`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`robokudo/src/robokudo/utils/world_descriptor.py:L17-L32`](../../../../../../robokudo/src/robokudo/utils/world_descriptor.py#L17-L32) (16 LOC)

```python
def load_world_descriptor(annotator: BaseAnnotator) -> BaseWorldDescriptor
```

**Explanation:** Load world descriptor from annotator parameters.

**Parameters:**
- `annotator`: `BaseAnnotator`

**Returns:** `BaseWorldDescriptor` — Returns `loader.load_world_descriptor(ros_pkg_name=ros_package, module_name=module_name)`.

**Implementation Details:**
- Key calls: `loader.load_world_descriptor`, `WorldDescriptorLoadError`, `module_loader.ModuleLoader`
- Raises: `WorldDescriptorLoadError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within robokudo (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `robokudo/src/robokudo/annotators/world_descriptor_bootstrap.py:228 (WorldDescriptorBootstrapAnnotator.update)`
