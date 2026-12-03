[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.inner_layer_edge`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/inner_layer_edge.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/inner_layer_edge.py) (85 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 3 total functions/methods (3 active, 0 test-only, 0 unreferenced)

## Overview

Defines `InnerLayerEdge` (single edge triple `(node, child_layer_index, child_node)`) and its vectorized structure-of-arrays container `InnerLayerEdges`, supporting concatenation (`InnerLayerEdges.concatenate`), length queries, and scalar edge iteration used throughout layer construction, pruning, folding, and stacking.

> **Module docstring:** Edges between the nodes of an inner layer and the nodes of its children.

## Contents

- **Classes:** [`InnerLayerEdge`](#class-innerlayeredge) (0 methods), [`InnerLayerEdges`](#class-innerlayeredges) (3 methods)

## Classes

### Class `InnerLayerEdge`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/inner_layer_edge.py:L19-L39`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/inner_layer_edge.py#L19-L39) | **Decorators:** `@dataclass` | **Class references:** 4 prod, 0 test

One edge of an inner layer: a node of that layer, and the node of one of its child
layers that it points at.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `node` | `int` | *(required)* | The index of the node inside the layer the edge belongs to. |
| `child_layer_index` | `int` | *(required)* | The index of the child layer the edge points into, within `InnerLayer.child_layers`. |
| `child_node` | `int` | *(required)* | The index of the node inside that child layer. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `InnerLayerEdges`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/inner_layer_edge.py:L43-L85`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/inner_layer_edge.py#L43-L85) | **Decorators:** `@dataclass` | **Class references:** 36 prod, 5 test

Several edges of an inner layer, stored as one array per field of
`InnerLayerEdge`.

The `k`-th entry of every array belongs to the `k`-th edge.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `nodes` | `NodeIndices` | *(required)* | The node of every edge, see `InnerLayerEdge.node`. |
| `child_layer_indices` | `npt.NDArray[np.int64]` | *(required)* | The child layer of every edge, see `InnerLayerEdge.child_layer_index`. |
| `child_nodes` | `NodeIndices` | *(required)* | The child node of every edge, see `InnerLayerEdge.child_node`. |

#### `InnerLayerEdges.concatenate`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/inner_layer_edge.py:L67-L76`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/inner_layer_edge.py#L67-L76) (10 LOC)

```python
@classmethod
def concatenate(cls, parts: list[InnerLayerEdges]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parts`: `list[InnerLayerEdges]` — The edges to join, in order.

**Returns:** `Self` — All edges of the parts.

**Implementation Details:**
- Key calls: `cls`, `np.concatenate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:282 (LayerFolding.fold_inner_layers)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:561 (ProductLayer.rebuild)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:594 (ProductLayer.marginal)`

#### `InnerLayerEdges.__len__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/inner_layer_edge.py:L78-L79`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/inner_layer_edge.py#L78-L79) (2 LOC)

```python
def __len__(self) -> int
```

**Explanation:** Returns the number of edges stored in this vectorized `InnerLayerEdges` container via `len(self.nodes)`.

**Returns:** `int`

**Implementation Details:**
- Key calls: `len`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `InnerLayerEdges.__iter__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/inner_layer_edge.py:L81-L85`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/inner_layer_edge.py#L81-L85) (5 LOC)

```python
def __iter__(self) -> Iterator[InnerLayerEdge]
```

**Explanation:** Yields one `InnerLayerEdge(int(node), int(child_layer_index), int(child_node))` dataclass instance per stored edge by zipping `nodes`, `child_layer_indices`, and `child_nodes`.

**Returns:** `Iterator[InnerLayerEdge]`

**Implementation Details:**
- Generator function (`yield`s values lazily).
- Key calls: `zip`, `InnerLayerEdge`, `int`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
