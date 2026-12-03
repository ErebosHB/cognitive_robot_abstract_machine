[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.utils`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/utils.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/utils.py) (29 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 0 classes, 1 top-level functions, 1 total functions/methods (1 active, 0 test-only, 0 unreferenced)

## Overview

Provides the `remap_indices` helper used across layer pruning routines to turn a boolean `keep_mask` into an integer old-to-new node index mapping (`-1` for pruned nodes) paired with the surviving node count.

> **Module docstring:** Remapping of node indices when a layered circuit is pruned.

## Contents

- **Top-Level Functions:** [`remap_indices`](#remap_indices)

## Top-Level Functions

### `remap_indices`

- **Kind:** `function` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/utils.py:L16-L29`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/utils.py#L16-L29) (14 LOC)

```python
def remap_indices(keep_mask: NodeMask) -> tuple[NodeIndices, int]
```

**Explanation:** Create an index remapping for a prune operation.

**Parameters:**
- `keep_mask`: `NodeMask` — A boolean mask of the entries that survive.

**Returns:** `tuple[NodeIndices, int]` — An array that maps old indices to new indices (`-1` for removed entries) and the number of surviving entries.

**Implementation Details:**
- Key calls: `np.arange`, `int`, `keep_mask.sum`, `np.full`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:529 (ProductLayer.rebuild)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:546 (ProductLayer.rebuild)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:857 (SumLayer.rebuild)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:865 (SumLayer.rebuild)`
