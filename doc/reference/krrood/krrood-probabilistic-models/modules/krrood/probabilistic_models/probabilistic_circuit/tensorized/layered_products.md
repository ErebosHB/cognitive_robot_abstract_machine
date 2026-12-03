[Master Index](../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.layered_products`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py) (233 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 2 classes, 0 top-level functions, 8 total functions/methods (8 active, 0 test-only, 0 unreferenced)

## Overview

Implements `LayeredProducts` and `ProductFactor` to realize `GroundableCircuit.multiply_nodes_by_mixtures` efficiently in tensorized circuits during relational grounding. Instead of creating separate layer subgraphs per latent point, stacks structurally aligned conditioned copies of each child template via `AlignedCopiesStacker`, deduplicates identical `(circuit, variables)` stacks before remapping variable indices, combines them with `DiracDeltaLayer`/discrete point-mass layers and exact-partition component roots, and emits a single `ProductLayer`.

> **Module docstring:** Products of conditioned copies of a circuit, stacked into one product layer.

## Contents

- **Classes:** [`ProductFactor`](#class-productfactor) (0 methods), [`LayeredProducts`](#class-layeredproducts) (8 methods)

## Classes

### Class `ProductFactor`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:L45-L63`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py#L45-L63) | **Decorators:** `@dataclass` | **Class references:** 6 prod, 0 test

One child layer of a product layer, with the node every product multiplies.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `layer` | `Layer` | *(required)* | The child layer. |
| `products` | `NodeIndices` | *(required)* | The products that multiply a node of the child layer. |
| `nodes` | `NodeIndices` | *(required)* | The node of the child layer every one of `products` multiplies. |

*No methods defined directly on this class (pure data/enum/marker class).*

### Class `LayeredProducts`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:L67-L233`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py#L67-L233) | **Decorators:** `@dataclass` | **Class references:** 2 prod, 0 test

Products of copies as one product layer, with node `i` the `i`-th product.

The conditioned copies of one circuit only differ in their weights, so they are
stacked into one layer graph instead of being built one copy at a time.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `products` | `ProductsOfCopies` | *(required)* | The products. |

#### `LayeredProducts.variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:L81-L90`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py#L81-L90) (10 LOC)

```python
@property
def variables(self) -> SortedSet[Variable]
```

**Explanation:** Read-only property returning `result`.

**Returns:** `SortedSet[Variable]` — The variables of the products.

**Implementation Details:**
- Key calls: `result.update`, `SortedSet`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 52, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1073 (LayeredProbabilisticCircuit.multiply_nodes_by_mixtures)`

#### `LayeredProducts.stacked_copies`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:L92-L115`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py#L92-L115) (24 LOC)

```python
def stacked_copies(self, copies: ConditionedCopies) -> StackedLayer
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `copies`: `ConditionedCopies` — Conditioned copies of a circuit.

**Returns:** `StackedLayer` — The copies stacked, with node `i` of the root belonging to the `i`-th product, over the variables of the circuit.

**Implementation Details:**
- Key calls: `stacked.layer.normalize`, `AlignedCopiesStacker().stack`, `AlignedCopiesStacker`, `circuit.root.log_conditional_of_point`, `circuit.encoded_point`, `StructuralQuery`, `QueryCache`, `layers.append`, `source.marginal`, `np.array`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:163 (LayeredProducts.conditioned_copy_factors)`

#### `LayeredProducts.product_indices`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:L118-L122`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py#L118-L122) (5 LOC)

```python
@property
def product_indices(self) -> NodeIndices
```

**Explanation:** Read-only property returning `np.arange(len(self.products.points))`.

**Returns:** `NodeIndices` — The index of every product.

**Implementation Details:**
- Key calls: `np.arange`, `len`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:157 (LayeredProducts.conditioned_copy_factors)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:206 (LayeredProducts.point_mass_factors)`

#### `LayeredProducts.product_layer`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:L124-L146`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py#L124-L146) (23 LOC)

```python
def product_layer(self, variables: SortedSet[Variable]) -> ProductLayer
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variables`: `SortedSet[Variable]` — The variables of the circuit the layer is attached to.

**Returns:** `ProductLayer` — The product layer.

**Implementation Details:**
- Key calls: `ProductLayer.from_edges`, `len`, `InnerLayerEdges`, `np.concatenate`, `np.full`, `enumerate`, `self.conditioned_copy_factors`, `self.point_mass_factors`, `self.component_factors`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1075 (LayeredProbabilisticCircuit.multiply_nodes_by_mixtures)`

#### `LayeredProducts.conditioned_copy_factors`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:L148-L171`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py#L148-L171) (24 LOC)

```python
def conditioned_copy_factors(self, variables: SortedSet[Variable]) -> list[ProductFactor]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variables`: `SortedSet[Variable]` — The variables of the circuit the layer is attached to.

**Returns:** `list[ProductFactor]` — A factor per conditioned copies, whose `i`-th node is the root of the `i`-th copy. Copies of the same circuit over the same variables are stacked once.

**Implementation Details:**
- Key calls: `id`, `tuple`, `self.stacked_copies`, `copy.deepcopy`, `layer.remap_variables`, `self.variable_remapping`, `stacked.nodes_of_copy`, `np.zeros`, `len`, `result.append` (+1 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:130 (LayeredProducts.product_layer)`

#### `LayeredProducts.variable_remapping`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:L174-L193`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py#L174-L193) (20 LOC)

```python
@staticmethod
def variable_remapping(copies: ConditionedCopies, variables: SortedSet[Variable]) -> VariableIndices
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `copies`: `ConditionedCopies` — Conditioned copies of a circuit.
- `variables`: `SortedSet[Variable]` — The variables of the circuit the layer is attached to.

**Returns:** `VariableIndices` — The index in `variables` of the new name of every variable of the copied circuit, `-1` for the variables the copies do not keep.

**Implementation Details:**
- Key calls: `np.array`, `variables.index`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:166 (LayeredProducts.conditioned_copy_factors)`

#### `LayeredProducts.point_mass_factors`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:L195-L217`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py#L195-L217) (23 LOC)

```python
def point_mass_factors(self, variables: SortedSet[Variable]) -> list[ProductFactor]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variables`: `SortedSet[Variable]` — The variables of the circuit the layer is attached to.

**Returns:** `list[ProductFactor]` — A factor per point mass variable, whose `i`-th node is the point mass of the `i`-th product.

**Implementation Details:**
- Key calls: `ProductFactor`, `LayeredProbabilisticCircuit.point_masses_layer`, `variables.index`, `make_dirac`, `self.products.point_masses.items`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:131 (LayeredProducts.product_layer)`

#### `LayeredProducts.component_factors`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:L219-L233`](../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py#L219-L233) (15 LOC)

```python
def component_factors(self, variables: SortedSet[Variable]) -> list[ProductFactor]
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `variables`: `SortedSet[Variable]` — The variables of the circuit the layer is attached to.

**Returns:** `list[ProductFactor]` — A factor per component, multiplied only by its own product.

**Implementation Details:**
- Key calls: `enumerate`, `copy.deepcopy`, `component.restore_variables`, `result.append`, `ProductFactor`, `np.array`, `np.zeros`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:132 (LayeredProducts.product_layer)`
