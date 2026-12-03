[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.stacked_copies`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py) (200 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 7 total functions/methods (7 active, 0 test-only, 0 unreferenced)

## Overview

Implements `StackedLayer` and `AlignedCopiesStacker` to merge multiple structurally identical copies of a layer DAG (differing only in parameters, such as copies conditioned on different points) into a single wider layer DAG. Shares unchanged layers (`is_shared=True`), concatenates differing leaf/inner layers with offset node indices, validates structural alignment (`CopiesNotAlignedError`), and memoizes shared DAG sublayers by first-copy identity.

> **Module docstring:** Stacking copies of one layer graph that differ only in their parameters, such as the
copies a structural pass makes of a circuit for several points, into one layer graph.

## Contents

- **Classes:** [`StackedLayer`](#class-stackedlayer) (5 methods), [`AlignedCopiesStacker`](#class-alignedcopiesstacker) (2 methods)

## Classes

### Class `StackedLayer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:L34-L142`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py#L34-L142) | **Decorators:** `@dataclass` | **Class references:** 15 prod, 0 test

A layer that holds the nodes of every copy of one layer.

Copy `c` occupies the block of nodes `c * nodes_per_copy` up to ``(c + 1) *
nodes_per_copy``, unless all copies are equal, in which case they share one block.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `layer` | `Layer` | *(required)* | The layer. |
| `nodes_per_copy` | `int` | *(required)* | The number of nodes of one copy. |
| `is_shared` | `bool` | *(required)* | Whether all copies are equal and share one block of nodes. |

#### `StackedLayer.shared`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:L58-L63`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py#L58-L63) (6 LOC)

```python
@classmethod
def shared(cls, layer: Layer) -> StackedLayer
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `layer`: `Layer` — A layer that every copy has unchanged.

**Returns:** `StackedLayer` — The layer, shared by all copies.

**Implementation Details:**
- Key calls: `cls`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:83 (StackedLayer.from_leaf_layer_copies)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:99 (StackedLayer.of_inner_layer_copies)`

#### `StackedLayer.nodes_of_copy`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:L65-L73`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py#L65-L73) (9 LOC)

```python
def nodes_of_copy(self, copy: int | NodeIndices, nodes: NodeIndices) -> NodeIndices
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `copy`: `int | NodeIndices` — The index of a copy, or of the copy of every node.
- `nodes`: `NodeIndices` — Nodes of that copy, as indices into one copy of the layer.

**Returns:** `NodeIndices` — The same nodes, as indices into this layer.

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:167 (LayeredProducts.conditioned_copy_factors)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:141 (StackedLayer.child_nodes_of_copy)`

#### `StackedLayer.from_leaf_layer_copies`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:L76-L84`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py#L76-L84) (9 LOC)

```python
@classmethod
def from_leaf_layer_copies(cls, *, copies: list[LeafLayer]) -> StackedLayer
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `copies`: `list[LeafLayer]` — The copies of a leaf layer.

**Returns:** `StackedLayer` — The copies as one layer, shared if they are all equal.

**Implementation Details:**
- Key calls: `cls`, `type(first).concatenate`, `type`, `all`, `copy.has_equal_parameters`, `cls.shared`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:968 (LeafLayer.stacked)`

#### `StackedLayer.of_inner_layer_copies`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:L87-L126`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py#L87-L126) (40 LOC)

```python
@classmethod
def of_inner_layer_copies(cls, copies: list[InnerLayer], stacked_child_layers: list[StackedLayer]) -> StackedLayer
```

**Explanation:** Stacks structurally aligned copies of an `InnerLayer` given their already-stacked `stacked_child_layers`. If all child layers are shared and all copies have equal edges (`has_equal_edges`), returns a single shared `StackedLayer`; otherwise concatenates every copy's `InnerLayerEdges` with node offsets `index * first.number_of_nodes`, remaps child node indices through `child_nodes_of_copy`, and builds the combined inner layer via `first.with_edges`.

**Parameters:**
- `copies`: `list[InnerLayer]` — The copies of an inner layer, one per copy of the graph.
- `stacked_child_layers`: `list[StackedLayer]` — The stacked copies of each of its child layers.

**Returns:** `StackedLayer` — The copies as one layer, shared if they and their children are equal.

**Implementation Details:**
- Key calls: `cls`, `first.with_edges`, `InnerLayerEdges`, `np.concatenate`, `enumerate`, `cls.child_nodes_of_copy`, `all`, `copy.has_equal_edges`, `cls.shared`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:874 (InnerLayer.stacked)`

#### `StackedLayer.child_nodes_of_copy`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:L129-L142`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py#L129-L142) (14 LOC)

```python
@staticmethod
def child_nodes_of_copy(copy: int, edges: InnerLayerEdges, stacked_child_layers: list[StackedLayer]) -> NodeIndices
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `copy`: `int` — The index of a copy.
- `edges`: `InnerLayerEdges` — The edges of that copy of an inner layer.
- `stacked_child_layers`: `list[StackedLayer]` — The stacked copies of each child layer.

**Returns:** `NodeIndices` — The child node of every edge, as an index into its stacked child layer.

**Implementation Details:**
- Key calls: `enumerate`, `child.nodes_of_copy`, `edges.child_nodes.copy`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:118 (StackedLayer.of_inner_layer_copies)`

### Class `AlignedCopiesStacker`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:L149-L200`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py#L149-L200) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 7 test

Stacks copies of one layer graph into one layer graph whose layers hold the nodes of
every copy.

The copies must share their structure: the same types of layers, connected the same
way, with the same number of nodes. They may differ in their parameters, as the
copies do that a structural pass makes of one circuit without pruning it. A layer
that is equal in every copy is shared rather than repeated.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `stacked_by_first_copy` | `dict[Layer, StackedLayer]` | `field(default_factory=dict)` | The result for every layer stacked so far, by its copy in the first graph.  The copies are aligned, so the copy in the first graph determines the copies in all other graphs: they are the layers at the same position. Keying by it alone lets a layer with several parents be stacked once, however it is reached. |

#### `AlignedCopiesStacker.stack`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:L169-L180`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py#L169-L180) (12 LOC)

```python
def stack(self, copies: list[Layer], path: tuple[int, ...]=()) -> StackedLayer
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `copies`: `list[Layer]` — The copies of a layer, one per copy of the graph.
- `path`: `tuple[int, ...]` = `()` — The index of the child layer taken at every step from the roots of the copies down to `copies`, to report where copies are not aligned.

**Returns:** `StackedLayer` — The copies, and the copies of everything below them, as one layer.

**Implementation Details:**
- Key calls: `self.stack_unseen`
- Raises: `CopiesNotAlignedError` (If the copies differ in their structure.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 6)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:113 (LayeredProducts.stacked_copies)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:197 (AlignedCopiesStacker.stack_unseen)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:184 (TestStackingConditionedCopies.test_node_of_every_copy_is_that_copy)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:199 (TestStackingConditionedCopies.test_layers_that_conditioning_leaves_unchanged_are_shared)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:212 (TestStackingConditionedCopies.test_equal_copies_are_one_shared_copy)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:228 (TestCopiesNotAligned.test_differing_roots_are_reported_at_the_empty_path)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:245 (TestCopiesNotAligned.test_differing_child_layers_are_reported_at_their_path)` (+1 more)

#### `AlignedCopiesStacker.stack_unseen`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:L182-L200`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py#L182-L200) (19 LOC)

```python
def stack_unseen(self, copies: list[Layer], path: tuple[int, ...]) -> StackedLayer
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `copies`: `list[Layer]` — The copies of a layer that was not stacked yet.
- `path`: `tuple[int, ...]` — The path of `stack` to the copies.

**Returns:** `StackedLayer` — The copies as one layer.

**Implementation Details:**
- Key calls: `type(first).stacked`, `type`, `self.stack`, `range`, `len`, `any`, `CopiesNotAlignedError`, `tuple`
- Raises: `CopiesNotAlignedError`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:179 (AlignedCopiesStacker.stack)`
