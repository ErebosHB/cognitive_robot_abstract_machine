[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.folding`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py) (311 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 4 classes, 0 top-level functions, 11 total functions/methods (11 active, 0 test-only, 0 unreferenced)

## Overview

Implements bottom-up height-based layer folding (`LayerFolding`, `LayersFoldedTogether`, `FoldedChildLayers`, `PositionsInFoldedLayer`) to accelerate layered circuits such as RAT-SPNs. Groups all `UnivariateInputLayer` subclasses of the same type, `ProductLayer`, or `SumLayer` at the same DAG height into a single wide layer—sorting folded input nodes by variable, storing folded products as `SparseEdgeMatrix`, and storing folded sums as `BlockEdgeMatrix` while remapping child indices through `PositionsInFoldedLayer`.

> **Module docstring:** Folding a layered circuit: every layer of one type at one height becomes one layer, so
that a circuit such as a RAT-SPN computes in a handful of batched operations.

## Contents

- **Classes:** [`PositionsInFoldedLayer`](#class-positionsinfoldedlayer) (0 methods), [`LayersFoldedTogether`](#class-layersfoldedtogether) (2 methods), [`FoldedChildLayers`](#class-foldedchildlayers) (3 methods), [`LayerFolding`](#class-layerfolding) (6 methods)

## Classes

### Class `PositionsInFoldedLayer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:L41-L54`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py#L41-L54) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 8 prod, 0 test

Where the nodes of one layer of a circuit went in the folded circuit.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `folded_layer` | `Layer` | *(required)* | The folded layer that holds them. |
| `positions` | `NodeIndices` | *(required)* | The node of `folded_layer` that every node of the original layer became. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LayersFoldedTogether`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:L58-L95`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py#L58-L95) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 3 prod, 0 test

Layers at one height that fold into one layer: the univariate input layers of one
type, the product layers or the sum layers.

Any other layer folds alone.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `height` | `int` | *(required)* | The longest number of layers from the layers down to a leaf. |
| `layers` | `list[Layer]` | *(required)* | The layers, at least one. |

#### `LayersFoldedTogether.is_foldable`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:L77-L83`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py#L77-L83) (7 LOC)

```python
@property
def is_foldable(self) -> bool
```

**Explanation:** Read-only property returning `isinstance(self.layers[0], (UnivariateInputLayer, SumLayer, ProductLayer))`.

**Returns:** `bool` — Whether layers other than the first may join these layers.

**Implementation Details:**
- Key calls: `isinstance`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:92 (LayersFoldedTogether.admits)`

#### `LayersFoldedTogether.admits`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:L85-L95`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py#L85-L95) (11 LOC)

```python
def admits(self, *, layer: Layer, height: int) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `layer`: `Layer` — A layer of the circuit.
- `height`: `int` — The height of the layer.

**Returns:** `bool` — Whether the layer folds together with these layers.

**Implementation Details:**
- Key calls: `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:207 (LayerFolding.layer_groups)`

### Class `FoldedChildLayers`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:L99-L155`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py#L99-L155) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 1 prod, 0 test

The folded layers that the children of inner layers folded together became, each
once, in the order the inner layers first point to them.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `positions_in_folded_layers` | `dict[Layer, PositionsInFoldedLayer]` | *(required)* | Where the nodes of every folded layer of the circuit went. |
| `layers` | `list[Layer]` | `field(default_factory=list)` | The folded child layers. |

#### `FoldedChildLayers.index_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:L115-L124`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py#L115-L124) (10 LOC)

```python
def index_of(self, *, folded_child: Layer) -> int
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `folded_child`: `Layer` — A folded layer, added to `layers` if it is not one.

**Returns:** `int` — Its index in `layers`.

**Implementation Details:**
- Key calls: `len`, `self.layers.append`, `enumerate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 6)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:139 (FoldedChildLayers.edges_of)`
- Test references: `test/krrood_probabilistic_models_test/test_rx/test_multivariate_leaf.py:140 (TestReadingTheColumnsOfTheLeaf.test_samples_land_in_the_columns_of_their_own_variables)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:206 (test_the_parameters_are_laid_out_by_the_variables_of_the_circuit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:347 (test_expectation_next_to_another_leaf)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:346 (test_expectation_next_to_another_leaf)`, `test/krrood_probabilistic_models_test/test_tensorized/test_multivariate_gaussian_layer.py:403 (test_samples_have_the_covariance_of_the_gaussian)` (+1 more)

#### `FoldedChildLayers.edges_of`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:L126-L147`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py#L126-L147) (22 LOC)

```python
def edges_of(self, *, layer: InnerLayer, first_node: int) -> InnerLayerEdges
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `layer`: `InnerLayer` — An inner layer folded with others, whose children are folded.
- `first_node`: `int` — The node of the folded layer the first node of `layer` becomes.

**Returns:** `InnerLayerEdges` — The edges of `layer` in the folded layer, into `layers`.

**Implementation Details:**
- Key calls: `InnerLayerEdges`, `enumerate`, `self.index_of`, `np.empty_like`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:284 (LayerFolding.fold_inner_layers)`

#### `FoldedChildLayers.column_offsets`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:L150-L155`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py#L150-L155) (6 LOC)

```python
@property
def column_offsets(self) -> NodeIndices
```

**Explanation:** Read-only property returning `np.cumsum([0] + [layer.number_of_nodes for layer in self.layers])`.

**Returns:** `NodeIndices` — The column of the first node of every layer of `layers` in the edge matrix of a sum layer over them.

**Implementation Details:**
- Key calls: `np.cumsum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:300 (LayerFolding.fold_inner_layers)`

### Class `LayerFolding`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:L162-L311`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py#L162-L311) | **Decorators:** `@dataclass(kw_only=True)` | **Class references:** 4 prod, 6 test

Folds the layers of a circuit with host parameters: the layers of every
`LayersFoldedTogether` become one layer, the sums storing their edges as a
`BlockEdgeMatrix`.

The folded circuit computes what the circuit computes.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `root` | `Layer` | *(required)* | The root of the circuit to fold. |
| `heights` | `dict[Layer, int]` | `field(init=False, default_factory=dict)` | The longest number of layers from every layer down to a leaf. |
| `positions_in_folded_layers` | `dict[Layer, PositionsInFoldedLayer]` | `field(init=False, default_factory=dict)` | Where the nodes of every layer folded so far went. |

#### `LayerFolding.__post_init__`

- **Kind:** `dunder` | **Usage:** 🔵 Active (Framework Hook) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:L188-L195`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py#L188-L195) (8 LOC)

```python
def __post_init__(self) -> None
```

**Explanation:** Compute the height of every layer, children first.

**Returns:** `None`

**Implementation Details:**
- Key calls: `reversed`, `self.root.all_layers`, `max`

**Usage & Call Sites:**
- Status: **🔵 Active (Framework Hook)** — Python data-model / protocol method on an active class (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)

#### `LayerFolding.layer_groups`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:L198-L214`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py#L198-L214) (17 LOC)

```python
@property
def layer_groups(self) -> list[LayersFoldedTogether]
```

**Explanation:** Read-only property returning `sorted(groups, key=lambda group: group.height)`.

**Returns:** `list[LayersFoldedTogether]` — The layers of the circuit, split into those folded together, lowest first, so that every child is folded before its parents.

**Implementation Details:**
- Key calls: `sorted`, `reversed`, `self.root.all_layers`, `next`, `group.admits`, `groups.append`, `LayersFoldedTogether`, `group.layers.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:221 (LayerFolding.folded_root)`

#### `LayerFolding.folded_root`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:L216-L223`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py#L216-L223) (8 LOC)

```python
def folded_root(self) -> Layer
```

**Explanation:** Implementation defined in source.

**Returns:** `Layer` — The root of the folded circuit, whose node `i` is node `i` of the root.

**Implementation Details:**
- Key calls: `self.positions_in_folded_layers.update`, `self.fold`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:332 (RegionGraph.to_probabilistic_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:822 (LayeredProbabilisticCircuit.folded)`

#### `LayerFolding.fold`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:L225-L239`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py#L225-L239) (15 LOC)

```python
def fold(self, *, layers: list[Layer]) -> dict[Layer, PositionsInFoldedLayer]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `layers`: `list[Layer]` — The layers of a `LayersFoldedTogether`, whose children are folded.

**Returns:** `dict[Layer, PositionsInFoldedLayer]` — Where the nodes of every layer went in the one layer they fold into.

**Implementation Details:**
- Key calls: `PositionsInFoldedLayer`, `np.arange`, `isinstance`, `self.fold_inner_layers`, `self.fold_input_layers`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:222 (LayerFolding.folded_root)`

#### `LayerFolding.fold_input_layers`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:L242-L267`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py#L242-L267) (26 LOC)

```python
@staticmethod
def fold_input_layers(*, layers: list[UnivariateInputLayer]) -> dict[Layer, PositionsInFoldedLayer]
```

**Explanation:** Folds multiple `UnivariateInputLayer` instances of the same concrete type into a single concatenated layer whose nodes are stably sorted by `node_variables`. Concatenates the input layers, slices and re-concatenates per unique variable to enforce sorted-variable invariant, computes the inverse permutation `position_in_folded = np.argsort(order)`, and returns a `PositionsInFoldedLayer` mapping for every original input layer.

**Parameters:**
- `layers`: `list[UnivariateInputLayer]` — Univariate input layers of one type.

**Returns:** `dict[Layer, PositionsInFoldedLayer]` — Where their nodes went in one layer, sorted by variable.

**Implementation Details:**
- Key calls: `PositionsInFoldedLayer`, `zip`, `np.cumsum`, `np.argsort`, `layer_type.concatenate`, `joined.select_nodes`, `np.unique`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:232 (LayerFolding.fold)`

#### `LayerFolding.fold_inner_layers`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:L269-L311`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py#L269-L311) (43 LOC)

```python
def fold_inner_layers(self, *, layers: list[InnerLayer]) -> dict[Layer, PositionsInFoldedLayer]
```

**Explanation:** Folds multiple same-height `ProductLayer` or `SumLayer` instances (whose children are already folded) into one combined inner layer. Remaps every original layer's edges through `FoldedChildLayers` with sequential node offsets, builds a `SparseEdgeMatrix`-backed `ProductLayer` for products or a `BlockEdgeMatrix`-backed `SumLayer` with concatenated `edge_log_weights` for sums, and returns each original layer's `PositionsInFoldedLayer` offset mapping.

**Parameters:**
- `layers`: `list[InnerLayer]` — Sum layers or product layers, whose children are folded.

**Returns:** `dict[Layer, PositionsInFoldedLayer]` — Where their nodes went in one layer, the nodes of `layers[k]` after those of the layers before it.

**Implementation Details:**
- Key calls: `PositionsInFoldedLayer`, `np.arange`, `zip`, `isinstance`, `ProductLayer.from_edges`, `SumLayer.from_entries`, `SparseEntries`, `np.concatenate`, `np.asarray`, `InnerLayerEdges.concatenate` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:234 (LayerFolding.fold)`
