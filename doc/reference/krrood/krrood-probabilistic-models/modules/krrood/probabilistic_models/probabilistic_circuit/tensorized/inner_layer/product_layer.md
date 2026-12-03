[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.product_layer`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py) (632 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 30 total functions/methods (29 active, 0 test-only, 1 unreferenced)

## Overview

Implements `ProductLayer` (`InnerLayer`) for vectorized decomposable product units with zero trainable parameters (`trains_without_host_copies = True`). Provides constructors (`product_of`, `node_wise_product_of`, `cross_product`, `from_edges`, `attach_child_layer`), exact decomposability checks (`is_decomposable_of_nodes`), Array-API numeric queries via `combine_factors` (`SUM` for log-likelihoods/moments, `PRODUCT` for CDF/simple-event probability), support/MPE intersection, top-down sample routing, single/batched structural truncation, pruning, marginalization, and identity-layer simplification.

> **Module docstring:** The layer of product units of a layered probabilistic circuit.

## Contents

- **Classes:** [`ProductLayer`](#class-productlayer) (30 methods)

## Classes

### Class `ProductLayer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L63-L632`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L63-L632) | **Bases:** `InnerLayer` | **Decorators:** `@dataclass(eq=False, repr=False)` | **Class references:** 28 prod, 19 test

A layer of product units.

Every node multiplies nodes of its child layers, possibly several of one child
layer, so its scope is the union of the scopes of its factors. A node of a child
layer may be a factor of several nodes.

#### `ProductLayer.product_of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L73-L85`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L73-L85) (13 LOC)

```python
@classmethod
def product_of(cls, child_layers: list[Layer]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `child_layers`: `list[Layer]` — The child layers, each contributing its first node.

**Returns:** `Self` — A product layer with a single node that multiplies the first node of every child layer.

**Implementation Details:**
- Key calls: `cls.from_edges`, `InnerLayerEdges`, `np.zeros`, `np.arange`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 9)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py:88 (uniform_measure_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:712 (LayeredProbabilisticCircuit.log_conditional_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1005 (LayeredProbabilisticCircuit.product_of)`
- Test references: `test/krrood_probabilistic_models_test/test_circuit_composition.py:176 (test_a_product_multiplies_the_probabilities_of_its_factors)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:184 (test_a_product_is_over_the_variables_of_all_of_its_factors)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:192 (test_a_product_of_one_factor_is_that_factor)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:201 (test_a_product_leaves_its_factors_as_they_are)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:208 (test_a_product_of_no_factor_raises)` (+4 more)

#### `ProductLayer.node_wise_product_of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L88-L100`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L88-L100) (13 LOC)

```python
@classmethod
def node_wise_product_of(cls, child_layers: list[Layer]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `child_layers`: `list[Layer]` — The child layers, all with the same number of nodes.

**Returns:** `Self` — A product layer whose node `i` multiplies node `i` of every child layer.

**Implementation Details:**
- Key calls: `cls.from_edges`, `InnerLayerEdges`, `np.repeat`, `np.arange`, `np.tile`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 0, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:460 (HiddenChowLiuTree.build_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:381 (RegionGraph.fully_factorized_input_layer)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:454 (RegionGraph.mixture_of_categories)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:420 (AbstractMultivariateGaussianLayer.log_conditional_of_point)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:101 (MixtureOfProductsCase.circuit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_leaf_variables_per_node.py:115 (MixtureOverFourVariables.separate)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:522 (test_only_the_given_nodes_multiply_the_attached_child_layer)`

#### `ProductLayer.cross_product`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L103-L118`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L103-L118) (16 LOC)

```python
@classmethod
def cross_product(cls, *, child_layers: list[Layer]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `child_layers`: `list[Layer]` — The child layers.

**Returns:** `Self` — A product layer with a node for every combination of one node of each child layer, the combinations in row-major order of the child layers.

**Implementation Details:**
- Key calls: `cls.from_edges`, `InnerLayerEdges`, `np.tile`, `np.arange`, `len`, `np.repeat`, `combinations.reshape`, `np.indices([child_layer.number_of_nodes for child_layer in child_layers]).reshape`, `np.indices`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:300 (RegionGraph.to_probabilistic_circuit)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:303 (test_a_cross_product_multiplies_every_combination_of_child_nodes)`

#### `ProductLayer.from_edges`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L121-L149`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L121-L149) (29 LOC)

```python
@classmethod
def from_edges(cls, child_layers: list[Layer], edges: InnerLayerEdges, number_of_nodes: int, edge_matrix_type: type[EdgeMatrix]=SparseEdgeMatrix) -> Self
```

**Explanation:** Constructs a `ProductLayer` over `child_layers` from vectorized `InnerLayerEdges` and `number_of_nodes`. Computes cumulative child-layer `offsets`, converts `(child_layer_index, child_node)` pairs to flat column indices `offsets[child_layer_indices] + child_nodes`, and builds the backing `edge_matrix_type` (default `SparseEdgeMatrix`).

**Parameters:**
- `child_layers`: `list[Layer]` — The child layers.
- `edges`: `InnerLayerEdges` — The edges from the nodes of the new layer into the child layers, at most one per node and child node.
- `number_of_nodes`: `int` — The number of nodes of the new layer.
- `edge_matrix_type`: `type[EdgeMatrix]` = `SparseEdgeMatrix` — The type of matrix to store the edges in.

**Returns:** `Self` — The product layer with these edges.

**Implementation Details:**
- Key calls: `cls`, `edge_matrix_type.from_edge_positions`, `np.asarray`, `MatrixShape2D`, `np.cumsum([0] + [child_layer.number_of_nodes for child_layer in child_layers]).astype`, `np.cumsum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (11 sites) (cross-pkg: 0, intra-pkg: 11, dynamic: 2, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:219 (ProductUnitsToProductLayerConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:289 (LayerFolding.fold_inner_layers)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:85 (ProductLayer.product_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:100 (ProductLayer.node_wise_product_of)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:118 (ProductLayer.cross_product)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:154 (ProductLayer.with_edges)` (+5 more)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:223 (test_decomposability_is_decided_per_node)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:259 (product_with_two_factors_in_one_child_layer)`, `test/krrood_probabilistic_models_test/test_tensorized/test_leaf_variables_per_node.py:136 (MixtureOverFourVariables.mixed)`

#### `ProductLayer.with_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L151-L156`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L151-L156) (6 LOC)

```python
def with_edges(self, child_layers: list[Layer], edges: InnerLayerEdges, copies: list[Self]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `child_layers`: `list[Layer]` — The child layers of the new layer.
- `edges`: `InnerLayerEdges` — The edges of the new layer, those of every copy as one block in the order of `copies`.
- `copies`: `list[Self]` — The layers whose edges are joined, this one among them, which give the weights of the edges.

**Returns:** `Self` — A layer of this type with these edges and one block of nodes per copy.

**Implementation Details:**
- Key calls: `self.from_edges`, `len`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.InnerLayer.with_edges`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:100 (StackedLayer.of_inner_layer_copies)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:123 (StackedLayer.of_inner_layer_copies)`

#### `ProductLayer.attach_child_layer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L158-L191`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L158-L191) (34 LOC)

```python
def attach_child_layer(self, child_layer: Layer, nodes: NodeIndices, child_nodes: NodeIndices)
```

**Explanation:** Mutates this `ProductLayer` in place to append a new `child_layer` and connect specified parent `nodes` to corresponding `child_nodes`. Rebuilds `self.edges` via `from_edges` preserving the current `EdgeMatrix` subclass, updates `self.child_layers` and `self.edges`, resets `_variables_cache`, and evicts the cached `inner_layer_edges` property; used by relational grounding (`multiply_nodes_by_mixtures`).

**Contract (Docstring):** Make some nodes of this layer multiply a node of another layer as well, in
place.

**Parameters:**
- `child_layer`: `Layer` — The layer to add as a child layer.
- `nodes`: `NodeIndices` — The nodes of this layer that get a new factor.
- `child_nodes`: `NodeIndices` — The node of `child_layer` every one of `nodes` multiplies.

**Implementation Details:**
- Mutates state: `self.child_layers`, `self.edges`
- Key calls: `self.__dict__.pop`, `self.reset_variables`, `self.from_edges`, `InnerLayerEdges`, `np.concatenate`, `np.asarray`, `np.full`, `len`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1104 (LayeredProbabilisticCircuit.multiply_nodes_by_mixtures)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:289 (test_attaching_a_child_layer_stores_its_factors)`, `test/krrood_probabilistic_models_test/test_tensorized/test_stacked_copies.py:529 (test_only_the_given_nodes_multiply_the_attached_child_layer)`

#### `ProductLayer.variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L194-L201`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L194-L201) (8 LOC)

```python
@property
def variables(self) -> VariableIndices
```

**Explanation:** Read-only property returning `self._variables_cache`.

**Returns:** `VariableIndices` — The sorted indices of the variables in the scope of this layer.

**Implementation Details:**
- Mutates state: `self._variables_cache`
- Key calls: `np.unique`, `np.concatenate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 86, tests: 37)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.variables`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:221 (ProductLayer.scope_width)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:324 (ProductLayer.support_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:347 (ProductLayer.log_mode_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:124 (MixtureOfProductsCase.circuit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:151 (MixtureOfProductsCase.moment_query)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:207 (test_probability_of_simple_event_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:204 (test_probability_of_simple_event_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:225 (test_moment_of_nodes_on_every_backend)` (+32 more)

#### `ProductLayer.number_of_own_parameters`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L204-L206`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L204-L206) (3 LOC)

```python
@property
def number_of_own_parameters(self) -> int
```

**Explanation:** Read-only property returning `0`.

**Returns:** `int` — The number of parameters stored in this layer alone.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_own_parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_own_parameters`

#### `ProductLayer.trains_without_host_copies`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L209-L213`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L209-L213) (5 LOC)

```python
@property
def trains_without_host_copies(self) -> bool
```

**Explanation:** `Layer.trains_without_host_copies` for product layers, which do.

**Returns:** `bool` — Whether a training step through this layer copies nothing from the host to the device of its parameters, as recording the step as a CUDA graph requires.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.trains_without_host_copies`

#### `ProductLayer.scope_width`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L216-L221`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L216-L221) (6 LOC)

```python
@property
def scope_width(self) -> int
```

**Explanation:** Read-only property returning `int(self.variables.max()) + 1 if len(self.variables) else 0`.

**Returns:** `int` — The number of variables up to the largest index in the scope of this layer, the width of the scopes it compares.

**Implementation Details:**
- Key calls: `len`, `int`, `self.variables.max`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:229 (ProductLayer.is_decomposable_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:233 (ProductLayer.is_decomposable_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:245 (ProductLayer.products_over)`

#### `ProductLayer.is_decomposable_of_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L223-L235`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L223-L235) (13 LOC)

```python
def is_decomposable_of_nodes(self) -> NodeMask
```

**Explanation:** A product node is decomposable if no variable is in the scope of more than one
of its factors.

**Returns:** `NodeMask` — Whether every node of this layer is decomposable, shape (#nodes,).

**Implementation Details:**
- Key calls: `occurrences.max`, `np.add.at`, `self.scopes_of_edges`, `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.is_decomposable_of_nodes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:440 (Layer.is_decomposable)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:225 (test_decomposability_is_decided_per_node)`

#### `ProductLayer.products_over`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L237-L246`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L237-L246) (10 LOC)

```python
def products_over(self, variables: VariableIndices) -> NodeMask
```

**Explanation:** Find the products over all of the variables, see `Layer.products_over`.

**Parameters:**
- `variables`: `VariableIndices` — Indices of variables.

**Returns:** `NodeMask` — The nodes whose scope contains every one of the variables.

**Implementation Details:**
- Key calls: `self.node_scopes(width=width)[:, variables].all`, `self.node_scopes`, `max`, `int`, `variables.max`, `np.asarray`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.products_over`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1037 (LayeredProbabilisticCircuit.lowest_product_nodes_over)`

#### `ProductLayer.combine_factors`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L250-L266`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L250-L266) (17 LOC)

```python
def combine_factors(self, *, child_results: list[BackendArray], reduction: RowReduction) -> BackendArray
```

**Explanation:** Combine, per node, the results of the child nodes it multiplies.

**Parameters:**
- `child_results`: `list[BackendArray]` — The result per child layer with the child nodes last, arrays of one backend.
- `reduction`: `RowReduction` — How the results of the factors are combined; a node without factors gets its identity.

**Returns:** `BackendArray` — The combined result with the nodes of this layer last, an array of that backend.

**Implementation Details:**
- Key calls: `self.edges.reduce_child_values_by_row`, `array_namespace(*child_results).concat`, `array_namespace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (5 sites) (cross-pkg: 0, intra-pkg: 5, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:276 (ProductLayer.log_likelihood_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:288 (ProductLayer.cumulative_distribution_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:307 (ProductLayer.probability_of_simple_event_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:378 (ProductLayer.moment_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:432 (ProductLayer.sum_of_factor_log_probabilities)`

#### `ProductLayer.log_likelihood_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L269-L278`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L269-L278) (10 LOC)

```python
@memoized
def log_likelihood_of_nodes(self, *, events: SampleArray, cache: QueryCache | None=None) -> SampleNodeValues
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_likelihood_of_nodes`):** Calculate the log-likelihood of every node of this layer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `events`: `SampleArray` — The events with shape (#events, #variables of the circuit).
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `SampleNodeValues` — The log-likelihoods with shape (#events, #nodes).

**Implementation Details:**
- Key calls: `self.combine_factors`, `child_layer.log_likelihood_of_nodes`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_likelihood_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 8)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_likelihood_of_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1507 (test_uniform_layer_likelihood)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:281 (test_product_layer_adds_the_log_likelihoods_of_factors_in_one_child_layer)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:278 (test_product_layer_adds_the_log_likelihoods_of_factors_in_one_child_layer)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:307 (test_a_cross_product_multiplies_every_combination_of_child_nodes)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:306 (test_a_cross_product_multiplies_every_combination_of_child_nodes)` (+3 more)

#### `ProductLayer.cumulative_distribution_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L281-L290`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L281-L290) (10 LOC)

```python
@memoized
def cumulative_distribution_of_nodes(self, *, events: SampleArray, cache: QueryCache | None=None) -> SampleNodeValues
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.cumulative_distribution_of_nodes`):** Calculate the cumulative distribution function of every node of this layer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `events`: `SampleArray` — The events with shape (#events, #variables of the circuit).
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `SampleNodeValues` — The values with shape (#events, #nodes).

**Implementation Details:**
- Key calls: `self.combine_factors`, `child_layer.cumulative_distribution_of_nodes`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.cumulative_distribution_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.cumulative_distribution_of_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1607 (test_a_symbolic_layer_has_no_cumulative_distribution)`

#### `ProductLayer.probability_of_simple_event_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L293-L313`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L293-L313) (21 LOC)

```python
@memoized
def probability_of_simple_event_of_nodes(self, *, event: SimpleEvent, variables: SortedSet, cache: QueryCache | None=None) -> NodeValues
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.probability_of_simple_event_of_nodes`):** Calculate the probability of a simple event for every node of this layer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `event`: `SimpleEvent` — The simple event.
- `variables`: `SortedSet` — The variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `NodeValues` — The probabilities with shape (#nodes,).

**Implementation Details:**
- Key calls: `namespace.reshape`, `self.combine_factors`, `array_namespace`, `child_layer.probability_of_simple_event_of_nodes`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.probability_of_simple_event_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.probability_of_simple_event_of_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:206 (test_probability_of_simple_event_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:201 (test_probability_of_simple_event_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:546 (test_dirac_delta_layer_probability_agrees_with_the_scalar_truncation)`

#### `ProductLayer.support_of_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L316-L336`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L316-L336) (21 LOC)

```python
@memoized
def support_of_nodes(self, variables: SortedSet, cache: QueryCache | None=None) -> list[Event]
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.support_of_nodes`):** Calculate the support of every node of this layer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `variables`: `SortedSet` — The variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `list[Event]` — One event per node.

**Implementation Details:**
- Key calls: `Event`, `self.iterate_edges`, `support.fill_missing_variables_pure`, `child_layer.support_of_nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.support_of_nodes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:316 (SumLayer.component_supports)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:529 (SumLayer.support_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:653 (SumLayer.is_deterministic_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1279 (test_the_support_of_a_sum_does_not_alter_the_support_of_its_children)`

#### `ProductLayer.log_mode_of_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L339-L363`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L339-L363) (25 LOC)

```python
@memoized
def log_mode_of_nodes(self, variables: SortedSet, cache: QueryCache | None=None) -> tuple[list[Event], NodeValues]
```

**Explanation:** Computes the exact MPE mode `Event` and log-likelihood for every node of a `ProductLayer` (memoized via `@memoized`). Recursively queries `child_layer.log_mode_of_nodes`, sums factor mode log-likelihoods per node, pads the first factor's mode event to the layer's full variable scope, intersects all subsequent factor mode events via `intersection_with`, and substitutes empty `Event()` for edgeless nodes.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_mode_of_nodes`):** Calculate the mode of every node of this layer.

**Parameters:**
- `variables`: `SortedSet` — The variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `tuple[list[Event], NodeValues]` — One event per node and the log-likelihoods of the modes.

**Implementation Details:**
- Key calls: `Event`, `self.iterate_edges`, `child_event.fill_missing_variables_pure`, `events[edge.node].intersection_with`, `np.zeros`, `child_layer.log_mode_of_nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_mode_of_nodes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:548 (SumLayer.log_mode_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1287 (test_the_mode_of_a_product_fills_in_the_variables_of_the_other_factors)`

#### `ProductLayer.moment_of_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L366-L381`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L366-L381) (16 LOC)

```python
@memoized
def moment_of_nodes(self, query: MomentQuery, variables: SortedSet, cache: QueryCache | None=None) -> NodeVariableValues
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.moment_of_nodes`):** Calculate the moment of every node of this layer.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `query`: `MomentQuery` — The order and center of the moment.
- `variables`: `SortedSet` — The variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `NodeVariableValues` — The moments with shape (#nodes, #variables of the circuit).

**Implementation Details:**
- Key calls: `self.combine_factors`, `child_layer.moment_of_nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 5)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.moment_of_nodes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:587 (SumLayer.moment_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:276 (UnivariateInputLayer.moment_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:163 (test_moments_are_those_of_the_distributions)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:225 (test_moment_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:222 (test_moment_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:451 (test_moment_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:450 (test_moment_of_nodes_on_every_backend)`

#### `ProductLayer.sample_forward`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L383-L398`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L383-L398) (16 LOC)

```python
def sample_forward(self, assignment: ForwardSampleAssignment, samples: SampleArray, variables: SortedSet)
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.sample_forward`):** Route the sample rows that the parents of this layer assigned to its nodes.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `assignment`: `ForwardSampleAssignment` — The rows assigned to every node of every layer so far.
- `samples`: `SampleArray` — The array the input layers write their samples into.
- `variables`: `SortedSet` — The variables of the circuit.

**Implementation Details:**
- Key calls: `self.iterate_edges`, `assignment.assign`, `assignment.rows_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.sample_forward`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:448 (LayeredProbabilisticCircuit.sample)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1141 (test_sampling_forward_fills_every_row_from_its_node)`

#### `ProductLayer._structural_pass`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L402-L423`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L402-L423) (22 LOC)

```python
def _structural_pass(self, child_results: list[LayerWithLogProbabilities], query: StructuralQuery) -> LayerWithLogProbabilities
```

**Explanation:** Accumulate the log-probabilities of the children of every node.

**Parameters:**
- `child_results`: `list[LayerWithLogProbabilities]` — The new child layers and the log-probabilities of their nodes.
- `query`: `StructuralQuery` — The query to record the result in.

**Returns:** `LayerWithLogProbabilities` — The new layer and the log-probabilities of its nodes.

**Implementation Details:**
- Key calls: `query.log_probabilities.record`, `LayerWithLogProbabilities`, `result.sum_of_factor_log_probabilities`, `self.__class__`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:450 (ProductLayer.log_truncated_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:504 (ProductLayer.log_conditional_of_point)`

#### `ProductLayer.sum_of_factor_log_probabilities`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L425-L437`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L425-L437) (13 LOC)

```python
def sum_of_factor_log_probabilities(self, child_results: list[LayerWithLogProbabilities]) -> NodeValues
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `child_results`: `list[LayerWithLogProbabilities]` — The log-probabilities of the nodes of every child layer.

**Returns:** `NodeValues` — The log-probability of every node, the sum over its factors.

**Implementation Details:**
- Key calls: `self.combine_factors`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 1, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:489 (ProductLayer.log_truncated_of_simple_events)`

#### `ProductLayer.log_truncated_of_simple_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L440-L450`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L440-L450) (11 LOC)

```python
@memoized
def log_truncated_of_simple_event(self, event: SimpleEvent, query: StructuralQuery, cache: QueryCache | None=None) -> LayerWithLogProbabilities
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_truncated_of_simple_event`):** Truncate every node of this layer to a simple event.

The returned layer has exactly as many nodes, in the same order, as this layer,
so that the edges of the parents stay valid. Nodes that became impossible are
reported with a log-probability of `-inf` and are removed by the following
`prune` pass.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `event`: `SimpleEvent` — The simple event to truncate to.
- `query`: `StructuralQuery` — The arguments of the truncation, which records the log- probabilities of the new layers.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `LayerWithLogProbabilities` — The truncated layer and the log-probabilities of its nodes.

**Implementation Details:**
- Key calls: `self._structural_pass`, `child_layer.log_truncated_of_simple_event`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_truncated_of_simple_event`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:727 (SumLayer.log_truncated_of_simple_event)`

#### `ProductLayer.log_truncated_of_simple_events`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L453-L491`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L453-L491) (39 LOC)

```python
@memoized
def log_truncated_of_simple_events(self, events: list[SimpleEvent], query: StructuralQuery, cache: QueryCache | None=None) -> LayerWithLogProbabilities
```

**Explanation:** Truncates a `ProductLayer` simultaneously across `K = len(events)` simple events by recursively calling `log_truncated_of_simple_events` on every child layer and tiling the layer's `InnerLayerEdges` `K` times with shifted row offsets `blocks * number_of_nodes` and shifted child-node offsets `blocks * node_counts[child_layer_indices]`. Constructs the replicated `ProductLayer` and records factor-summed node log-probabilities in `query.log_probabilities`.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_truncated_of_simple_events`):** Truncate this layer to several simple events at once.

The result holds one copy of every node per event: the node `i` truncated to the
`k`-th event sits at index `k * self.number_of_nodes + i`. Truncating to an
event with many simple sets this way keeps the number of *layers* constant and
grows the parameter blocks instead, where truncating once per simple set and
mixing the results produces one set of layers per simple set and takes the layered
representation apart.

Only valid if `can_truncate_in_one_batch` holds for every layer below.

**Parameters:**
- `events`: `list[SimpleEvent]` — The simple events to truncate to.
- `query`: `StructuralQuery` — The arguments of the truncation, which records the log-probabilities of the new layers.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `LayerWithLogProbabilities` — The truncated layer and the log-probabilities of its nodes.

**Implementation Details:**
- Key calls: `query.log_probabilities.record`, `LayerWithLogProbabilities`, `result.sum_of_factor_log_probabilities`, `self.from_edges`, `type`, `InnerLayerEdges`, `np.tile`, `np.array`, `child_layer.log_truncated_of_simple_events`, `np.repeat` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_truncated_of_simple_events`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:740 (SumLayer.log_truncated_of_simple_events)`

#### `ProductLayer.log_conditional_of_point`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L494-L504`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L494-L504) (11 LOC)

```python
@memoized
def log_conditional_of_point(self, point: PartialPointType, query: StructuralQuery, cache: QueryCache | None=None) -> LayerWithLogProbabilities
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_conditional_of_point`):** Condition every node of this layer on a partial point.

See `log_truncated_of_simple_event` for the contract of the result.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `point`: `PartialPointType` — The partial point.
- `query`: `StructuralQuery` — The arguments of the conditioning, which records the log- probabilities of the new layers.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `LayerWithLogProbabilities` — The conditioned layer and the log-probabilities of its nodes.

**Implementation Details:**
- Key calls: `self._structural_pass`, `child_layer.log_conditional_of_point`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_conditional_of_point`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:791 (SumLayer.log_conditional_of_point)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:104 (LayeredProducts.stacked_copies)`

#### `ProductLayer.required_child_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L506-L517`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L506-L517) (12 LOC)

```python
def required_child_nodes(self, alive: NodeMask, log_probabilities: LogProbabilitiesOfLayers) -> list[tuple[Layer, NodeMask]]
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.required_child_nodes`):** Determine which nodes of the direct children a set of live nodes still needs.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `alive`: `NodeMask` — The live nodes of this layer.
- `log_probabilities`: `LogProbabilitiesOfLayers` — The log-probabilities of the structural query.

**Returns:** `list[tuple[Layer, NodeMask]]` — One `(child layer, mask)` pair per child layer.

**Implementation Details:**
- Key calls: `enumerate`, `np.zeros`, `result.append`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.required_child_nodes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:603 (Layer.prune)`

#### `ProductLayer.rebuild`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L519-L564`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L519-L564) (46 LOC)

```python
def rebuild(self, needed: dict[int, NodeMask], rebuilt: dict[int, Layer | None]) -> Layer | None
```

**Explanation:** Reconstructs a pruned `ProductLayer` during the bottom-up phase of `Layer.prune`. Remaps surviving `alive` node indices, drops unused child layers, returns `None` immediately if any referenced child layer was pruned away completely (since a product with an impossible factor is impossible), remaps surviving child node indices, and builds a compacted `ProductLayer` preserving `type(self.edges)`.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.rebuild`):** Create the pruned version of this layer.

**Parameters:**
- `needed`: `dict[int, NodeMask]` — The live node mask of every layer, keyed by layer id.
- `rebuilt`: `dict[int, Layer | None]` — The already pruned child layers, keyed by the id of the original layer. A value of `None` marks a layer that lost all of its nodes.

**Returns:** `Layer | None` — The pruned layer, or `None` if no node survives.

**Implementation Details:**
- Key calls: `self.from_edges`, `InnerLayerEdges.concatenate`, `type`, `enumerate`, `mask.any`, `rebuilt.get`, `id`, `remap_indices`, `new_edges.append`, `InnerLayerEdges` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.rebuild`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:613 (Layer.prune)`

#### `ProductLayer.marginal`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L567-L604`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L567-L604) (38 LOC)

```python
@memoized
def marginal(self, kept: VariableMask, cache: QueryCache | None=None) -> Layer | None
```

**Explanation:** Marginalizes a `ProductLayer` to variables marked `True` in `kept` (memoized). Recursively marginalizes each child layer (skipping children that marginalize to `None`), filters edges to surviving child nodes via `child_layer.nodes_over`, remaps both child and parent node indices via `np.cumsum(...) - 1`, and returns a new `ProductLayer` over surviving nodes or `None` if no child survives.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.marginal`):** Restrict this layer to a subset of the variables.

A node over none of the kept variables marginalizes to one: it is removed, and
the edges of the parents to it are dropped.

**Parameters:**
- `kept`: `VariableMask` — The variables of the circuit to keep.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current pass.

**Returns:** `Layer | None` — The marginal of the nodes of `nodes_over`, in their order, or `None` if no node is over a kept variable.

**Implementation Details:**
- Key calls: `self.from_edges`, `InnerLayerEdges`, `np.cumsum`, `int`, `kept_nodes.sum`, `type`, `InnerLayerEdges.concatenate`, `self.nodes_over`, `enumerate`, `child_layer.marginal` (+6 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 2, tests: 4)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.marginal`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1053 (LayeredProbabilisticCircuit.remove_variables_in_place)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1080 (test_marginal_of_one_variable)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1114 (test_marginal_of_a_discrete_variable)`, `test/krrood_probabilistic_models_test/test_tensorized/test_leaf_variables_per_node.py:316 (test_a_marginal_that_splits_mixed_leaf_layers)`, `test/krrood_probabilistic_models_test/test_tensorized/test_leaf_variables_per_node.py:317 (test_a_marginal_that_splits_mixed_leaf_layers)`

#### `ProductLayer.simplify`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L607-L615`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L607-L615) (9 LOC)

```python
@memoized
def simplify(self, cache: QueryCache | None=None) -> Layer
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.simplify`):** Remove layers that have no effect on the represented distribution.

This collapses the identity sum and product layers that the structural queries
introduce. Nested layers of the same type are left alone: merging them would
have to fuse the parameter blocks of layers with different numbers of nodes.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Parameters:**
- `cache`: `QueryCache | None` = `None` — The shared cache of the current pass.

**Returns:** `Layer` — The simplified layer.

**Implementation Details:**
- Key calls: `result.is_identity`, `self.__class__`, `child_layer.simplify`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.simplify`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:712 (LayeredProbabilisticCircuit.log_conditional_in_place)`

#### `ProductLayer.is_identity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:L617-L632`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py#L617-L632) (16 LOC)

```python
def is_identity(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether this layer forwards its single child layer unchanged.

**Implementation Details:**
- Key calls: `bool`, `np.array_equal`, `len`, `np.unique`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:613 (ProductLayer.simplify)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:925 (SumLayer.simplify)`
