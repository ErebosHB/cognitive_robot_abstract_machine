[Master Index](../../../../../../../../README.md) / [Package Guide (`krrood/krrood-probabilistic-models`)](../../../../../../README.md)

# Module `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.sum_layer`

- **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py) (944 lines)
- **Package / Subpackage:** `krrood/krrood-probabilistic-models`
- **Definitions:** 1 classes, 0 top-level functions, 47 total functions/methods (46 active, 0 test-only, 1 unreferenced)

## Overview

Implements `SumLayer` (`HasParameterArrays`, `InnerLayer`) for vectorized mixture units storing edge `log_weights` laid out by `self.edges` (`trains_without_host_copies = True`). Provides constructors (`from_entries`, `mixture_of`, `from_edges`, `mixture_of_pieces`, `concatenation_of_pieces`), numerically stable per-node normalization, batched log-weighted (`LOG_SUM_EXP`) and linear-weighted (`SUM`/`PRODUCT`) reductions across any Array API backend, MPE/support/determinism queries (`are_pairwise_disjoint` cross-package active), multinomial top-down sample routing (`route_rows_of_node`), Bayesian weight-updating structural passes, batched multi-event replication, pruning, marginalization, and identity simplification.

> **Module docstring:** The layer of sum units of a layered probabilistic circuit.

## Contents

- **Classes:** [`SumLayer`](#class-sumlayer) (47 methods)

## Classes

### Class `SumLayer`

**Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L77-L944`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L77-L944) | **Bases:** `HasParameterArrays`, `InnerLayer` | **Decorators:** `@dataclass(eq=False, repr=False)` | **Class references:** 39 prod, 43 test

A layer of sum units.

All nodes of a sum layer have the same scope, which is the scope of its child
layers.

#### Fields

| Field | Type | Default | Description |
|---|---|---|---|
| `log_weights` | `BackendArray` | *(required)* | The logarithmic weight of every edge, laid out as `edges` stores values.  It is the only array an array backend may replace. |

#### `SumLayer.from_entries`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L93-L120`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L93-L120) (28 LOC)

```python
@classmethod
def from_entries(cls, child_layers: list[Layer], log_weights: SparseEntries, number_of_nodes: int, edge_matrix_type: type[EdgeMatrix]=SparseEdgeMatrix) -> Self
```

**Explanation:** Constructs a `SumLayer` over `child_layers` from `SparseEntries` `(data, rows, columns)` and `number_of_nodes`. Builds an `edge_matrix_type` (default `SparseEdgeMatrix`) of shape `(number_of_nodes, total_child_nodes)` and packs `log_weights` via `edges.stored_values(entries=log_weights, padding=-np.inf)`.

**Parameters:**
- `child_layers`: `list[Layer]` — The child layers.
- `log_weights`: `SparseEntries` — The logarithmic weight of every edge, at the node and the column of its child node.
- `number_of_nodes`: `int` — The number of nodes of the new layer.
- `edge_matrix_type`: `type[EdgeMatrix]` = `SparseEdgeMatrix` — The type of matrix to store the edges in.

**Returns:** `Self` — The sum layer with these edges and weights.

**Implementation Details:**
- Key calls: `cls`, `edges.stored_values`, `edge_matrix_type.from_edge_positions`, `MatrixShape2D`, `sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (13 sites) (cross-pkg: 0, intra-pkg: 13, dynamic: 2, tests: 6)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/rustworkx_to_tensorized.py:182 (SumUnitsToSumLayerConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/hidden_chow_liu_tree/hidden_chow_liu_tree.py:467 (HiddenChowLiuTree.build_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:352 (RegionGraph.fully_connected_sum_layer)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/structure/region_graph/region_graph.py:457 (RegionGraph.mixture_of_categories)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/folding.py:293 (LayerFolding.fold_inner_layers)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:140 (SumLayer.mixture_of)` (+7 more)
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:104 (MixtureOfProductsCase.circuit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:114 (MixtureOfProductsCase.circuit)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:351 (test_an_impossible_node_is_removed_but_its_siblings_survive)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1269 (test_the_support_of_a_sum_does_not_alter_the_support_of_its_children)`, `test/krrood_probabilistic_models_test/test_tensorized/test_leaf_variables_per_node.py:102 (MixtureOverFourVariables.circuit_with_root_over)` (+1 more)

#### `SumLayer.mixture_of`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L123-L146`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L123-L146) (24 LOC)

```python
@classmethod
def mixture_of(cls, child_layers: list[Layer], log_weights: Iterable[float]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `child_layers`: `list[Layer]` — The child layers, each contributing its first node.
- `log_weights`: `Iterable[float]` — The logarithmic weight of every child layer.

**Returns:** `Self` — A sum layer with a single node that mixes the first node of every child layer.

**Implementation Details:**
- Key calls: `cls.from_entries`, `SparseEntries`, `np.zeros`, `len`, `np.cumsum`, `NumberOfWeightsMismatchError`, `np.array`, `list`
- Raises: `NumberOfWeightsMismatchError` (If there is not one weight per child layer.)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 15)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:540 (LayeredProbabilisticCircuit.log_truncated_in_place)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:988 (LayeredProbabilisticCircuit.mixture_of)`
- Test references: `test/krrood_probabilistic_models_test/test_circuit_composition.py:106 (test_a_mixture_weights_every_component)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:114 (test_a_mixture_normalizes_weights_that_do_not_sum_to_one)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:126 (test_a_mixture_is_over_the_variables_of_its_components)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:132 (test_a_mixture_of_one_component_is_that_component)`, `test/krrood_probabilistic_models_test/test_circuit_composition.py:141 (test_a_mixture_leaves_its_components_as_they_are)` (+10 more)

#### `SumLayer.from_edges`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L149-L182`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L149-L182) (34 LOC)

```python
@classmethod
def from_edges(cls, child_layers: list[Layer], edges: InnerLayerEdges, log_weights: EdgeValues, number_of_nodes: int, edge_matrix_type: type[EdgeMatrix]=SparseEdgeMatrix) -> Self
```

**Explanation:** Constructs a `SumLayer` from `InnerLayerEdges` and aligned `log_weights` by computing child-layer column `offsets`, translating `(child_layer_index, child_node)` pairs into flat columns, and delegating to `from_entries`.

**Parameters:**
- `child_layers`: `list[Layer]` — The child layers.
- `edges`: `InnerLayerEdges` — The edges from the nodes of the new layer into the child layers.
- `log_weights`: `EdgeValues` — The logarithmic weight of every edge.
- `number_of_nodes`: `int` — The number of nodes of the new layer.
- `edge_matrix_type`: `type[EdgeMatrix]` = `SparseEdgeMatrix` — The type of matrix to store the edges in.

**Returns:** `Self` — The sum layer with these edges and weights.

**Implementation Details:**
- Key calls: `cls.from_entries`, `SparseEntries`, `np.concatenate([[0], np.cumsum([child_layer.number_of_nodes for child_layer in child_layers])]).astype`, `np.concatenate`, `np.cumsum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (4 sites) (cross-pkg: 0, intra-pkg: 4, dynamic: 2, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py:169 (uniform_layer_of_assignment)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:356 (SumLayer.with_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:145 (LayerNode.as_circuit)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:1083 (LayeredProbabilisticCircuit.multiply_nodes_by_mixtures)`

#### `SumLayer.mixture_of_pieces`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L185-L228`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L185-L228) (44 LOC)

```python
@classmethod
def mixture_of_pieces(cls, pieces: list[LayerWithLogProbabilities]) -> LayerWithLogProbabilities
```

**Explanation:** Creates a `SumLayer` mixing multiple same-node-count `LayerWithLogProbabilities` pieces produced when a structural query splits input nodes (e.g., multi-interval continuous truncation). Concatenates pieces sharing the same concrete `Layer` type into one child layer to avoid layer proliferation, wires row `i` to piece `k`'s node `i` with edge log-weight equal to `piece.log_probabilities[i]`, and computes combined node log-probabilities via `np.logaddexp.reduce`.

**Contract (Docstring):** Mix the pieces a structural query splits every node of a layer into.

Node `i` of the result mixes node `i` of every piece, weighted by the
probability of that piece. Pieces of the same type are joined into one child
layer, so the number of layers does not grow with the number of pieces.

**Parameters:**
- `pieces`: `list[LayerWithLogProbabilities]` — The pieces, each with as many nodes as the layer that was split, and the log-probabilities of their nodes.

**Returns:** `LayerWithLogProbabilities` — The mixture and the log-probabilities of its nodes.

**Implementation Details:**
- Key calls: `LayerWithLogProbabilities`, `cls.from_entries`, `np.logaddexp.reduce`, `SparseEntries`, `np.concatenate`, `np.tile`, `np.arange`, `len`, `pieces_by_type.items`, `child_layers.append` (+5 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/continuous_layer_with_density.py:104 (ContinuousLayerWithDensity.log_truncated_of_assignment)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/multivariate_gaussian/base.py:312 (AbstractMultivariateGaussianLayer.log_truncated_of_hyperrectangles)`

#### `SumLayer.concatenation_of_pieces`

- **Kind:** `classmethod` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L231-L267`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L231-L267) (37 LOC)

```python
@classmethod
def concatenation_of_pieces(cls, *, pieces: list[LayerWithLogProbabilities]) -> LayerWithLogProbabilities
```

**Explanation:** Concatenates multiple `LayerWithLogProbabilities` pieces into a single layer preserving node order: returns the sole piece directly when `len(pieces) == 1`, concatenates directly via `layer_type.concatenate` when all pieces share one `LeafLayer` subclass, and otherwise wraps heterogeneous or inner pieces under a zero-log-weight identity-routing `SumLayer`.

**Contract (Docstring):** Join the pieces a query splits the nodes of a layer into, in their order.

A single piece stays as it is, leaf pieces of one type become one layer, and
other pieces a sum layer with one child of weight one per node.

**Parameters:**
- `pieces`: `list[LayerWithLogProbabilities]` — The pieces, in the order of their nodes, and the log- probabilities of their nodes.

**Returns:** `LayerWithLogProbabilities` — The joined layer and the log-probabilities of its nodes.

**Implementation Details:**
- Key calls: `LayerWithLogProbabilities`, `cls.from_entries`, `SparseEntries`, `np.zeros`, `np.arange`, `len`, `issubclass`, `layer_type.concatenate`, `next`, `iter` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:437 (UnivariateInputLayer.log_truncated_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:520 (UnivariateInputLayer.log_conditional_of_point)`

#### `SumLayer.variables`

- **Kind:** `property` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L270-L277`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L270-L277) (8 LOC)

```python
@property
def variables(self) -> VariableIndices
```

**Explanation:** Returns and caches in `_variables_cache` the sorted unique union of `child_layer.variables` across all `self.child_layers`. Actively accessed across tests and cross-package inspections.

**Returns:** `VariableIndices` — The sorted indices of the variables in the scope of this layer.

**Implementation Details:**
- Mutates state: `self._variables_cache`
- Key calls: `np.unique`, `np.concatenate`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (6 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 90, tests: 85)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.variables`
- Polymorphic/dynamic production references: `experiments/src/experiments/circuit_learning/measurements.py:347 (QueryMeasurement.conditioning_speeds)`, `experiments/src/experiments/circuit_learning/measurements.py:423 (QueryMeasurement.cells_of_test_rows)`, `experiments/src/experiments/circuit_learning/measurements.py:422 (QueryMeasurement.cells_of_test_rows)`, `experiments/src/experiments/circuit_learning/measurements.py:500 (QueryMeasurement.is_support_deterministic_over_first_variable)`, `experiments/src/experiments/circuit_learning/measurements.py:504 (QueryMeasurement.is_support_deterministic_over_first_variable)`, `experiments/src/experiments/circuit_learning/measurements.py:502 (QueryMeasurement.is_support_deterministic_over_first_variable)` (+84 more)
- Test references: `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_hidden_chow_liu_tree.py:57 (test_chow_liu_tree_joins_the_most_dependent_pairs)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_hidden_chow_liu_tree.py:99 (test_hidden_chow_liu_tree_is_a_normalized_decomposable_circuit)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_hidden_chow_liu_tree.py:113 (test_hidden_chow_liu_tree_has_one_mixture_of_the_hidden_states_at_its_root)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_hidden_chow_liu_tree.py:167 (test_same_seed_gives_the_same_circuit_and_another_seed_another.log_likelihoods)`, `test/krrood_probabilistic_models_test/test_learning/test_hidden_chow_liu_tree/test_hidden_chow_liu_tree.py:181 (test_equal_initial_weights_start_from_the_uniform_distribution)` (+80 more)

#### `SumLayer.number_of_own_parameters`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L280-L281`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L280-L281) (2 LOC)

```python
@property
def number_of_own_parameters(self) -> int
```

**Explanation:** Read-only property returning `self.edges.number_of_edges`.

**Returns:** `int` — The number of parameters stored in this layer alone.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_own_parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.number_of_own_parameters`
- Test references: `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:213 (number_of_sum_weights)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:225 (number_of_input_parameters)`

#### `SumLayer.trains_without_host_copies`

- **Kind:** `property` | **Usage:** ⚫ Unreferenced (Static) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L284-L288`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L284-L288) (5 LOC)

```python
@property
def trains_without_host_copies(self) -> bool
```

**Explanation:** `Layer.trains_without_host_copies` for sum layers, which do.

**Returns:** `bool` — Whether a training step through this layer copies nothing from the host to the device of its parameters, as recording the step as a CUDA graph requires.

**Usage & Call Sites:**
- Status: **⚫ Unreferenced (Static)** — No static production or test references found (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.trains_without_host_copies`

#### `SumLayer.parameters`

- **Kind:** `property` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L291-L292`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L291-L292) (2 LOC)

```python
@property
def parameters(self) -> list[BackendArray]
```

**Explanation:** Read-only property returning `[self.log_weights]`.

**Returns:** `list[BackendArray]` — The parameter arrays, the only arrays an array backend may replace. All of them belong to one backend.

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.parameters, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.parameters) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 11)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.parameters`
- Test references: `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:70 (test_a_region_graph_builds_a_layered_circuit_with_numpy_parameters)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:83 (test_the_circuit_of_a_region_graph_moves_to_jax_with_the_same_likelihoods)`, `test/krrood_probabilistic_models_test/test_region_graphs/test_layered_region_graph.py:102 (test_region_graphs_with_the_same_seed_build_circuits_with_the_same_parameters)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:68 (parameters_shifted)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:81 (test_circuit_parameters_hold_the_parameters_of_every_layer_once)` (+6 more)

#### `SumLayer.copy_with_parameters`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L294-L296`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L294-L296) (3 LOC)

```python
def copy_with_parameters(self, *, parameters: list[BackendArray]) -> Self
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `parameters`: `list[BackendArray]` — Arrays of one backend in the order and with the shapes of `parameters`.

**Returns:** `Self` — A copy of this part with these parameter arrays, sharing its structure.

**Implementation Details:**
- Key calls: `dataclasses.replace`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 6)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.has_parameter_arrays.HasParameterArrays.copy_with_parameters`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.copy_with_parameters`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/learning/parameters/expectation_maximization/layer_maximization.py:284 (SumLayerMaximization.maximized_parameters)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:93 (test_a_copy_with_other_parameters_keeps_shared_layers_shared)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:110 (test_a_copy_with_scaled_weights_answers_with_the_new_weights)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:117 (test_a_copy_with_scaled_weights_answers_with_the_new_weights)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:260 (test_training_a_jax_circuit_raises_the_log_likelihood_of_its_data)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:293 (test_training_a_torch_circuit_raises_the_log_likelihood_of_its_data)` (+1 more)

#### `SumLayer.validate_own`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L298-L303`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L298-L303) (6 LOC)

```python
def validate_own(self)
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.validate_own`):** Check the shapes of the parameters stored in this layer alone.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `tuple`, `ShapeMismatchError`, `super().validate_own`, `super`
- Raises: `ShapeMismatchError` (If a shape is inconsistent.)

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.InnerLayer.validate_own, krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.validate_own) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.InnerLayer.validate_own`, `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.validate_own`

#### `SumLayer.nodes_with_components`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L307-L310`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L307-L310) (4 LOC)

```python
def nodes_with_components(self) -> NodeMask
```

**Explanation:** Implementation defined in source.

**Returns:** `NodeMask` — One flag per node of this layer, all unset, since a layer that does not mix has no node that mixes. A layer that mixes sets the flag of every node that does.

**Implementation Details:**
- Key calls: `np.zeros`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.nodes_with_components) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.nodes_with_components`

#### `SumLayer.component_supports`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L312-L326`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L312-L326) (15 LOC)

```python
def component_supports(self, variables: SortedSet, cache: QueryCache | None=None) -> list[NodeComponentSupports]
```

**Explanation:** Computes a `NodeComponentSupports` record for every node of this `SumLayer` by evaluating `child_layer.support_of_nodes(variables, cache=cache)` for each child and collecting each node's incident child support `Event` objects in edge order. Used by `LayeredProbabilisticCircuit.mixtures_over` for support-determinism verification.

**Parameters:**
- `variables`: `SortedSet` — The variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current pass.

**Returns:** `list[NodeComponentSupports]` — No components for any node of this layer, since a layer that does not mix has none to describe. A layer that mixes answers what every component of every node models.

**Implementation Details:**
- Key calls: `self.iterate_edges`, `result[edge.node].supports.append`, `NodeComponentSupports`, `range`, `child_layer.support_of_nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.component_supports`
- Polymorphic/dynamic production references: `experiments/src/experiments/circuit_learning/measurements.py:504 (QueryMeasurement.is_support_deterministic_over_first_variable)`

#### `SumLayer.mixture_components`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L328-L337`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L328-L337) (10 LOC)

```python
def mixture_components(self) -> list[tuple[Layer, int]]
```

**Explanation:** Implementation defined in source.

**Returns:** `list[tuple[Layer, int]]` — The child layer and node of every component this layer mixes, if it is a single sum node, otherwise nothing.

**Implementation Details:**
- Key calls: `int`, `zip`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.mixture_components) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.mixture_components`

#### `SumLayer.values_of_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L339-L346`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L339-L346) (8 LOC)

```python
def values_of_edges(self, child_results: list[npt.NDArray]) -> npt.NDArray
```

**Explanation:** Take the value of the child node of every edge.

**Parameters:**
- `child_results`: `list[npt.NDArray]` — The result per child layer, child nodes last.

**Returns:** `npt.NDArray` — One value per edge, the edges last.

**Implementation Details:**
- Key calls: `np.concatenate`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:701 (SumLayer._structural_pass)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:813 (SumLayer.live_edges)`

#### `SumLayer.has_equal_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L348-L351`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L348-L351) (4 LOC)

```python
def has_equal_edges(self, other: Self) -> bool
```

**Explanation:** Implementation defined in source.

**Parameters:**
- `other`: `Self` — A layer of the same type and shape.

**Returns:** `bool` — Whether both layers have the same edges, with the same weights.

**Implementation Details:**
- Delegates partially to `super()`.
- Key calls: `super().has_equal_edges`, `super`, `np.array_equal`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.InnerLayer.has_equal_edges`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:97 (StackedLayer.of_inner_layer_copies)`

#### `SumLayer.with_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L353-L362`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L353-L362) (10 LOC)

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
- Key calls: `self.from_edges`, `np.concatenate`, `len`, `type`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.InnerLayer.with_edges`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:100 (StackedLayer.of_inner_layer_copies)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/stacked_copies.py:123 (StackedLayer.of_inner_layer_copies)`

#### `SumLayer.store_edges_as`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L364-L375`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L364-L375) (12 LOC)

```python
def store_edges_as(self, edge_matrix_type: type[EdgeMatrix])
```

**Explanation:** Store the log-weights in the new matrix too, see
`InnerLayer.store_edges_as`.

**Parameters:**
- `edge_matrix_type`: `type[EdgeMatrix]` — The type of edge matrix, for instance `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.edge_matrix.DenseEdgeMatrix` for a layer whose nodes are connected to most child nodes.

**Implementation Details:**
- Delegates partially to `super()`.
- Mutates state: `self.log_weights`
- Key calls: `self.edges.stored_values`, `super().store_edges_as`, `super`, `SparseEntries`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.InnerLayer.store_edges_as`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:403 (LayeredProbabilisticCircuit.store_edges_as)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:295 (test_storing_the_edges_in_another_matrix_keeps_the_log_likelihood)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:116 (RandomSumProductNetworkCase.layered)`

#### `SumLayer.edge_log_weights`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L380-L384`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L380-L384) (5 LOC)

```python
@property
def edge_log_weights(self) -> EdgeValues
```

**Explanation:** Read-only property returning `self.edges.edge_values(stored=self.log_weights)`.

**Returns:** `EdgeValues` — The logarithmic weight of every edge, in the order of `edges`.

**Implementation Details:**
- Key calls: `self.edges.edge_values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (8 sites) (cross-pkg: 0, intra-pkg: 8, dynamic: 3, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/adapters/rustworkx_tensorized/tensorized_to_rustworkx.py:89 (SumLayerToSumUnitsConverter.convert)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:350 (SumLayer.has_equal_edges)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:370 (SumLayer.store_edges_as)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:705 (SumLayer._structural_pass)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:767 (SumLayer.log_truncated_of_simple_events)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:812 (SumLayer.live_edges)` (+2 more)

#### `SumLayer.log_normalization_constants`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L387-L393`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L387-L393) (7 LOC)

```python
@property
def log_normalization_constants(self) -> NodeValues
```

**Explanation:** Read-only property returning `self.edges.reduce_by_row(values=self.log_weights, reduction=RowReduction.LOG_SUM_EXP)`.

**Returns:** `NodeValues` — `log(sum(exp(w)))` over the weights of each node, shape (#nodes,).

**Implementation Details:**
- Key calls: `self.edges.reduce_by_row`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_normalization_constants`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:402 (SumLayer.normalized_log_weights)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:480 (SumLayer.log_weighted_sum)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:780 (SumLayer.log_truncated_of_simple_events)`

#### `SumLayer.normalized_log_weights`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L396-L403`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L396-L403) (8 LOC)

```python
@property
def normalized_log_weights(self) -> BackendArray
```

**Explanation:** Read-only property returning `self.log_weights - self.edges.values_of_rows(values=self.log_normalization_constants)`.

**Returns:** `BackendArray` — The logarithmic weights normalized per node, laid out as `log_weights`.

**Implementation Details:**
- Key calls: `self.edges.values_of_rows`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 1, tests: 1)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:410 (SumLayer.normalized_edge_log_weights)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:418 (SumLayer.normalized_weights)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:426 (SumLayer.normalize_own)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:204 (comparable_parameters)`

#### `SumLayer.normalized_edge_log_weights`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L406-L410`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L406-L410) (5 LOC)

```python
@property
def normalized_edge_log_weights(self) -> EdgeValues
```

**Explanation:** Read-only property returning `self.edges.edge_values(stored=self.normalized_log_weights)`.

**Returns:** `EdgeValues` — The logarithmic weight of every edge, normalized per node.

**Implementation Details:**
- Key calls: `self.edges.edge_values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:556 (SumLayer.log_mode_of_nodes)`

#### `SumLayer.normalized_weights`

- **Kind:** `property` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L413-L423`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L413-L423) (11 LOC)

```python
@property
def normalized_weights(self) -> BackendArray
```

**Explanation:** Read-only property returning `self.namespace.where(self.namespace.isfinite(shifted), self.namespace.exp(shifted), 0.0)`.

**Returns:** `BackendArray` — The weights in linear space normalized per node, laid out as `log_weights`.

**Implementation Details:**
- Key calls: `self.namespace.where`, `self.namespace.isfinite`, `self.namespace.exp`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 3)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:444 (SumLayer._weighted_forward)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:600 (SumLayer.sample_forward)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:445 (test_a_step_size_blends_the_weights_and_moments_toward_the_full_update)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:443 (test_a_step_size_blends_the_weights_and_moments_toward_the_full_update)`, `test/krrood_probabilistic_models_test/test_tensorized/test_tensorized_expectation_maximization.py:442 (test_a_step_size_blends_the_weights_and_moments_toward_the_full_update)`

#### `SumLayer.normalize_own`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L425-L426`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L425-L426) (2 LOC)

```python
def normalize_own(self)
```

**Explanation (Inherited from `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.normalize_own`):** Normalize the parameters stored in this layer alone in-place.

Concrete subclass implementation fulfilling the inherited base-class contract.

**Implementation Details:**
- Mutates state: `self.log_weights`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 2, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.normalize_own`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/factories.py:179 (uniform_layer_of_assignment)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:989 (LayeredProbabilisticCircuit.mixture_of)`

#### `SumLayer._weighted_forward`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L430-L446`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L430-L446) (17 LOC)

```python
def _weighted_forward(self, *, child_results: list[SampleNodeValues]) -> SampleNodeValues
```

**Explanation:** Combine the results of the child layers of a linear (non-logarithmic) query
whose results have the nodes in the last axis.

**Parameters:**
- `child_results`: `list[SampleNodeValues]` — The result per child layer, shape (..., #child nodes).

**Returns:** `SampleNodeValues` — The result for the nodes of this layer, shape (..., #nodes).

**Implementation Details:**
- Key calls: `self.edges.reduce_child_values_by_row`, `self.namespace.concat`, `EdgeWeighting`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 3, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:458 (SumLayer._weighted_forward_over_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:501 (SumLayer.cumulative_distribution_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:521 (SumLayer.probability_of_simple_event_of_nodes)`

#### `SumLayer._weighted_forward_over_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L448-L460`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L448-L460) (13 LOC)

```python
def _weighted_forward_over_nodes(self, *, child_results: list[NodeVariableValues]) -> NodeVariableValues
```

**Explanation:** Combine the results of the child layers of a query whose results have the nodes
in the first axis, such as the moments.

**Parameters:**
- `child_results`: `list[NodeVariableValues]` — The result per child layer, shape (#child nodes, ...).

**Returns:** `NodeVariableValues` — The result for the nodes of this layer, shape (#nodes, ...).

**Implementation Details:**
- Key calls: `self._weighted_forward`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:590 (SumLayer.moment_of_nodes)`

#### `SumLayer.log_weighted_sum`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L462-L481`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L462-L481) (20 LOC)

```python
def log_weighted_sum(self, *, child_results: list[SampleNodeValues]) -> SampleNodeValues
```

**Explanation:** Reduce the log-results of the child layers with the normalized log-weights.

**Parameters:**
- `child_results`: `list[SampleNodeValues]` — The log-results per child layer, with shape (..., #nodes of the child layer).

**Returns:** `SampleNodeValues` — The log-result of the nodes of this layer with shape (..., #nodes).

**Implementation Details:**
- Key calls: `self.edges.reduce_child_values_by_row`, `self.namespace.concat`, `EdgeWeighting`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:491 (SumLayer.log_likelihood_of_nodes)`

#### `SumLayer.log_likelihood_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L484-L491`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L484-L491) (8 LOC)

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
- Key calls: `self.log_weighted_sum`, `child_layer.log_likelihood_of_nodes`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_likelihood_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 8)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_likelihood_of_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:269 (test_training_a_jax_circuit_raises_the_log_likelihood_of_its_data)`, `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:301 (test_training_a_torch_circuit_raises_the_log_likelihood_of_its_data)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1507 (test_uniform_layer_likelihood)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:281 (test_product_layer_adds_the_log_likelihoods_of_factors_in_one_child_layer)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:278 (test_product_layer_adds_the_log_likelihoods_of_factors_in_one_child_layer)` (+3 more)

#### `SumLayer.cumulative_distribution_of_nodes`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L494-L501`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L494-L501) (8 LOC)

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
- Key calls: `self._weighted_forward`, `child_layer.cumulative_distribution_of_nodes`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.cumulative_distribution_of_nodes) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.cumulative_distribution_of_nodes`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1607 (test_a_symbolic_layer_has_no_cumulative_distribution)`

#### `SumLayer.probability_of_simple_event_of_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L504-L522`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L504-L522) (19 LOC)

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
- Key calls: `self.namespace.reshape`, `self._weighted_forward`, `child_layer.probability_of_simple_event_of_nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 3)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.probability_of_simple_event_of_nodes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:589 (AbstractContinuousLayer.probability_of_simple_event_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:206 (test_probability_of_simple_event_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:201 (test_probability_of_simple_event_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:546 (test_dirac_delta_layer_probability_agrees_with_the_scalar_truncation)`

#### `SumLayer.support_of_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L525-L541`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L525-L541) (17 LOC)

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
- Key calls: `Event`, `self.iterate_edges`, `child_layer.support_of_nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (3 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 3, tests: 2)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.support_of_nodes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:320 (ProductLayer.support_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:316 (SumLayer.component_supports)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:653 (SumLayer.is_deterministic_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1273 (test_the_support_of_a_sum_does_not_alter_the_support_of_its_children)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1279 (test_the_support_of_a_sum_does_not_alter_the_support_of_its_children)`

#### `SumLayer.log_mode_of_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L544-L577`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L544-L577) (34 LOC)

```python
@memoized
def log_mode_of_nodes(self, variables: SortedSet, cache: QueryCache | None=None) -> tuple[list[Event], NodeValues]
```

**Explanation:** Computes the exact MPE mode `Event` and maximal log-likelihood for every node of a deterministic `SumLayer` (memoized). Evaluates `log_weight + child_value` across every edge using `normalized_edge_log_weights`, tracks all tied maximal child mode events per node, unions (`|`) tied candidates into one `Event` per node, and returns `(modes, best_value)`.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_mode_of_nodes`):** Calculate the mode of every node of this layer.

**Parameters:**
- `variables`: `SortedSet` — The variables of the circuit.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current query.

**Returns:** `tuple[list[Event], NodeValues]` — One event per node and the log-likelihoods of the modes.

**Implementation Details:**
- Key calls: `modes.append`, `Event`, `zip`, `self.iterate_edges`, `candidates[edge.node].append`, `range`, `np.full`, `child_layer.log_mode_of_nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_mode_of_nodes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:343 (ProductLayer.log_mode_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1287 (test_the_mode_of_a_product_fills_in_the_variables_of_the_other_factors)`

#### `SumLayer.moment_of_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L580-L590`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L580-L590) (11 LOC)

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
- Key calls: `self._weighted_forward_over_nodes`, `child_layer.moment_of_nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 5)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.moment_of_nodes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:373 (ProductLayer.moment_of_nodes)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/input_layer/base.py:276 (UnivariateInputLayer.moment_of_nodes)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_binomial_layer.py:163 (test_moments_are_those_of_the_distributions)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:225 (test_moment_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_inner_layers_on_array_backends.py:222 (test_moment_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:451 (test_moment_of_nodes_on_every_backend)`, `test/krrood_probabilistic_models_test/test_tensorized/test_input_layers_on_array_backends.py:450 (test_moment_of_nodes_on_every_backend)`

#### `SumLayer.sample_forward`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L592-L604`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L592-L604) (13 LOC)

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
- Key calls: `enumerate`, `assignment.rows_of`, `self.route_rows_of_node`, `self.edges.pad`, `np.asarray`, `self.edges.edge_values`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.sample_forward`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:448 (LayeredProbabilisticCircuit.sample)`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_layers.py:1141 (test_sampling_forward_fills_every_row_from_its_node)`

#### `SumLayer.route_rows_of_node`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L606-L644`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L606-L644) (39 LOC)

```python
def route_rows_of_node(self, node: int, rows: SampleRows, weights: EdgeValues, assignment: ForwardSampleAssignment)
```

**Explanation:** Partitions the sample row indices `rows` assigned to one sum `node` across its outgoing child edges during top-down sampling. Gathers padded edge weights via `self.edges.gather[node]`, renormalizes `probabilities / total` (skipping zero-total nodes), draws child counts with `np.random.multinomial`, shuffles `rows` in place and splits them into contiguous chunks, and assigns each non-empty chunk to the target child node in `assignment`.

**Contract (Docstring):** Split the sample rows of one node among its children, in proportion to the
weights of its edges.

**Parameters:**
- `node`: `int` — The index of the node.
- `rows`: `SampleRows` — The sample rows assigned to the node.
- `weights`: `EdgeValues` — The normalized weight of every edge, followed by the zero weight of the padding slot.
- `assignment`: `ForwardSampleAssignment` — The assignment to route the rows into.

**Implementation Details:**
- Key calls: `np.flatnonzero`, `assignment.assign`, `np.split`, `np.cumsum`, `np.random.shuffle`, `np.random.multinomial`, `len`, `probabilities.sum`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:604 (SumLayer.sample_forward)`

#### `SumLayer.is_deterministic_of_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L646-L669`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L646-L669) (24 LOC)

```python
def is_deterministic_of_nodes(self, variables: SortedSet, cache: QueryCache) -> NodeMask
```

**Explanation:** A sum node is deterministic if its children have pairwise disjoint supports.

**Parameters:**
- `variables`: `SortedSet` — The variables of the circuit.
- `cache`: `QueryCache` — The shared cache of the supports computed so far.

**Returns:** `NodeMask` — Whether every node of this layer is deterministic, shape (#nodes,).

**Implementation Details:**
- Key calls: `np.array`, `self.are_pairwise_disjoint`, `self.iterate_edges`, `supports_per_node[edge.node].append`, `range`, `child_layer.support_of_nodes`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.is_deterministic_of_nodes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:463 (Layer.is_deterministic)`

#### `SumLayer.are_pairwise_disjoint`

- **Kind:** `staticmethod` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L672-L681`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L672-L681) (10 LOC)

```python
@staticmethod
def are_pairwise_disjoint(events: list[Event]) -> bool
```

**Explanation:** Checks whether every unordered pair of `Event` objects in `events` has an empty intersection (`event.intersection_with(other=other).is_empty()`). Used by `SumLayer.is_deterministic_of_nodes` and cross-package checks (e.g., `experiments/circuit_learning/measurements.py`).

**Parameters:**
- `events`: `list[Event]` — The events to compare.

**Returns:** `bool` — Whether no two of the events intersect.

**Implementation Details:**
- Key calls: `all`, `event.intersection_with(other=other).is_empty`, `event.intersection_with`, `enumerate`

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Directly called/accessed from other packages (1 sites) (cross-pkg: 1, intra-pkg: 1, dynamic: 0, tests: 0)
- Cross-package callers: `experiments/src/experiments/circuit_learning/measurements.py:508 (QueryMeasurement.is_support_deterministic_over_first_variable)`
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:665 (SumLayer.is_deterministic_of_nodes)`

#### `SumLayer._structural_pass`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L685-L717`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L685-L717) (33 LOC)

```python
def _structural_pass(self, child_results: list[LayerWithLogProbabilities], query: StructuralQuery) -> LayerWithLogProbabilities
```

**Explanation:** Implements the shared Bayesian weight-update step for single-event truncation and point conditioning on a `SumLayer`. Adds each child node's query log-probability (`values_of_edges`) to the layer's existing `edge_log_weights`, constructs a new `SumLayer` with the updated weights and `child_results` layers (keeping the same `EdgeMatrix`), and records `result.log_normalization_constants` as the new node log-probabilities in `query.log_probabilities`.

**Contract (Docstring):** Update the weights of this layer with the log-probabilities of its children.

The new weight of an edge is its old weight times the probability of the event
under the child, and the probability of a node is the sum of its new weights.

**Parameters:**
- `child_results`: `list[LayerWithLogProbabilities]` — The new child layers and the log-probabilities of their nodes.
- `query`: `StructuralQuery` — The query to record the result in.

**Returns:** `LayerWithLogProbabilities` — The new layer and the log-probabilities of its nodes.

**Implementation Details:**
- Key calls: `query.log_probabilities.record`, `LayerWithLogProbabilities`, `self.__class__`, `self.edges.stored_values`, `SparseEntries`, `self.values_of_edges`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 2, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:730 (SumLayer.log_truncated_of_simple_event)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:794 (SumLayer.log_conditional_of_point)`

#### `SumLayer.log_truncated_of_simple_event`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L720-L730`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L720-L730) (11 LOC)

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
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:447 (ProductLayer.log_truncated_of_simple_event)`

#### `SumLayer.log_truncated_of_simple_events`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L733-L781`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L733-L781) (49 LOC)

```python
@memoized
def log_truncated_of_simple_events(self, events: list[SimpleEvent], query: StructuralQuery, cache: QueryCache | None=None) -> LayerWithLogProbabilities
```

**Explanation:** Truncates a `SumLayer` across `K = len(events)` simple events in one batched pass (memoized). Recursively obtains `K`-replicated child layers, replicates edge rows and columns block-by-block into each event's slice of every child layer, updates edge log-weights by adding each replicated child node's log-probability, builds the `K * number_of_nodes` `SumLayer` preserving `type(self.edges)`, and records its `log_normalization_constants`.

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
- Key calls: `query.log_probabilities.record`, `LayerWithLogProbabilities`, `self.from_entries`, `SparseEntries`, `type`, `np.tile`, `np.concatenate`, `np.repeat`, `np.arange`, `np.diff` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.log_truncated_of_simple_events`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:464 (ProductLayer.log_truncated_of_simple_events)`

#### `SumLayer.log_conditional_of_point`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L784-L794`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L784-L794) (11 LOC)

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
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:501 (ProductLayer.log_conditional_of_point)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_products.py:104 (LayeredProducts.stacked_copies)`

#### `SumLayer.live_edges`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L796-L814`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L796-L814) (19 LOC)

```python
def live_edges(self, alive: NodeMask, log_probabilities: LogProbabilitiesOfLayers) -> EdgeMask
```

**Explanation:** Determine the edges that survive a prune.

**Parameters:**
- `alive`: `NodeMask` — The live nodes of this layer.
- `log_probabilities`: `LogProbabilitiesOfLayers` — The log-probabilities of the structural query.

**Returns:** `EdgeMask` — Which edges survive.

**Implementation Details:**
- Key calls: `self.values_of_edges`, `log_probabilities.alive_nodes_of`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Directly called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 1, dynamic: 0, tests: 0)
- Intra-package callers: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:819 (SumLayer.required_child_nodes)`

#### `SumLayer.required_child_nodes`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L816-L830`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L816-L830) (15 LOC)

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
- Key calls: `enumerate`, `np.zeros`, `result.append`, `self.live_edges`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.required_child_nodes`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:603 (Layer.prune)`

#### `SumLayer.rebuild`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L832-L875`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L832-L875) (44 LOC)

```python
def rebuild(self, needed: dict[int, NodeMask], rebuilt: dict[int, Layer | None]) -> Layer | None
```

**Explanation:** Rebuilds a pruned `SumLayer` during the bottom-up phase of `Layer.prune`. Keeps only edges whose parent node is alive, whose weight exceeds `-np.inf`, and whose target child node survived in a non-`None` rebuilt child layer; remaps surviving parent nodes and child columns contiguously, returning a compacted `SumLayer` or `None` if no edges survive.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.rebuild`):** Create the pruned version of this layer.

**Parameters:**
- `needed`: `dict[int, NodeMask]` — The live node mask of every layer, keyed by layer id.
- `rebuilt`: `dict[int, Layer | None]` — The already pruned child layers, keyed by the id of the original layer. A value of `None` marks a layer that lost all of its nodes.

**Returns:** `Layer | None` — The pruned layer, or `None` if no node survives.

**Implementation Details:**
- Key calls: `self.from_entries`, `SparseEntries`, `type`, `remap_indices`, `enumerate`, `rebuilt.get`, `id`, `(kept & of_child).any`, `sum`, `new_child_layers.append` (+2 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 1, tests: 0)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.rebuild`
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/base.py:613 (Layer.prune)`

#### `SumLayer.marginal`

- **Kind:** `method` | **Usage:** 🟢 Active (Cross-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L878-L912`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L878-L912) (35 LOC)

```python
@memoized
def marginal(self, kept: VariableMask, cache: QueryCache | None=None) -> Layer | None
```

**Explanation:** Marginalizes a `SumLayer` to variables marked `True` in `kept` (memoized). Recursively marginalizes child layers, retains edges pointing to child nodes with non-empty remaining scope (`child_layer.nodes_over`), recomputes contiguous parent and child indices via `np.cumsum(...) - 1`, and returns a new `SumLayer` preserving `type(self.edges)` or `None` if no child survives.

**Inherited Contract (`krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.marginal`):** Restrict this layer to a subset of the variables.

A node over none of the kept variables marginalizes to one: it is removed, and
the edges of the parents to it are dropped.

**Parameters:**
- `kept`: `VariableMask` — The variables of the circuit to keep.
- `cache`: `QueryCache | None` = `None` — The shared cache of the current pass.

**Returns:** `Layer | None` — The marginal of the nodes of `nodes_over`, in their order, or `None` if no node is over a kept variable.

**Implementation Details:**
- Key calls: `self.from_entries`, `SparseEntries`, `np.cumsum`, `int`, `kept_nodes.sum`, `type`, `self.nodes_over`, `enumerate`, `child_layer.marginal`, `child_layer.nodes_over` (+4 more)

**Usage & Call Sites:**
- Status: **🟢 Active (Cross-Package)** — Polymorphically called/accessed across packages (1 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 14)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.marginal`
- Polymorphic/dynamic production references: `experiments/src/experiments/circuit_learning/measurements.py:506 (QueryMeasurement.is_support_deterministic_over_first_variable)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/layered_probabilistic_circuit.py:959 (LayeredProbabilisticCircuit._mixtures_of_layer_over)`
- Test references: `test/krrood_probabilistic_models_test/test_region_graphs/test_region_graph.py:379 (test_classification_circuit_predicts_a_distribution_over_the_target)`, `test/krrood_probabilistic_models_test/test_tensorized/test_folding.py:268 (test_folded_marginal)`, `test/krrood_probabilistic_models_test/test_tensorized/test_folding.py:267 (test_folded_marginal)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1080 (test_marginal_of_one_variable)`, `test/krrood_probabilistic_models_test/test_tensorized/test_layered_probabilistic_circuit.py:1114 (test_marginal_of_a_discrete_variable)` (+9 more)

#### `SumLayer.simplify`

- **Kind:** `method` | **Usage:** 🔵 Active (Polymorphic Override) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L915-L927`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L915-L927) (13 LOC)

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
- Key calls: `result.is_identity`, `self.__class__`, `self.namespace.asarray`, `child_layer.simplify`

**Usage & Call Sites:**
- Status: **🔵 Active (Polymorphic Override)** — Overrides actively-used base/protocol method (krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.simplify) (cross-pkg: 0, intra-pkg: 0, dynamic: 0, tests: 1)
- Overrides: `krrood.probabilistic_models.probabilistic_circuit.tensorized.inner_layer.base.Layer.simplify`
- Test references: `test/krrood_probabilistic_models_test/test_tensorized/test_circuit_parameters_and_training.py:176 (test_a_structural_query_of_a_jax_circuit_raises)`

#### `SumLayer.is_identity`

- **Kind:** `method` | **Usage:** 🟢 Active (Intra-Package) | **Source:** [`krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:L929-L944`](../../../../../../../../../../krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py#L929-L944) (16 LOC)

```python
def is_identity(self) -> bool
```

**Explanation:** Implementation defined in source.

**Returns:** `bool` — Whether this layer passes its single child layer through unchanged, so that it can be removed without changing the distribution.

**Implementation Details:**
- Key calls: `bool`, `np.array_equal`, `len`, `np.unique`

**Usage & Call Sites:**
- Status: **🟢 Active (Intra-Package)** — Polymorphically called/accessed within krrood (2 sites) (cross-pkg: 0, intra-pkg: 0, dynamic: 2, tests: 0)
- Polymorphic/dynamic production references: `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/product_layer.py:613 (ProductLayer.simplify)`, `krrood/krrood-probabilistic-models/src/krrood/probabilistic_models/probabilistic_circuit/tensorized/inner_layer/sum_layer.py:925 (SumLayer.simplify)`
